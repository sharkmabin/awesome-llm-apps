import os
import json
from datetime import datetime
from typing import List, Dict, Any, Optional
from tools.pipeline.search_agent import search_agent_run
from tools.pipeline.scrape_agent import scrape_agent_run
from tools.pipeline.script_agent import script_agent_run
from tools.pipeline.image_generate_agent import image_generation_agent_run
from db.config import get_tracking_db_path, get_podcasts_db_path, get_tasks_db_path
from db.podcast_configs import get_podcast_config, get_all_podcast_configs
from db.agent_config_v2 import AVAILABLE_LANGS
from utils.tts_engine_selector import generate_podcast_audio
from utils.load_api_keys import load_api_key
from tools.session_state_manager import _save_podcast_to_database_sync

PODCAST_ASSETS_DIR = "podcasts"


def get_language_name(language_code: str) -> str:
    language_map = {lang["code"]: lang["name"] for lang in AVAILABLE_LANGS}
    return language_map.get(language_code, "English")


def convert_script_to_audio_format(podcast_data: Dict[str, Any]) -> Dict[str, List[Dict[str, Any]]]:
    speaker_map = {"ALEX": 1, "MORGAN": 2}
    dict_entries = []
    for section in podcast_data.get("sections", []):
        for dialog in section.get("dialog", []):
            speaker = dialog.get("speaker", "ALEX")
            text = dialog.get("text", "")
            if text and speaker in speaker_map:
                dict_entries.append({"text": text, "speaker": speaker_map[speaker]})
    return {"entries": dict_entries}


def generate_podcast_from_prompt_v2(
    prompt: str,
    openai_api_key: str,
    tracking_db_path: Optional[str] = None,
    podcasts_db_path: Optional[str] = None,
    output_dir: str = PODCAST_ASSETS_DIR,
    tts_engine: str = "kokoro",
    language_code: str = "en",
    podcast_script_prompt: Optional[str] = None,
    image_prompt: Optional[str] = None,
    debug: bool = False,
) -> Dict[str, Any]:
    if tracking_db_path is None:
        tracking_db_path = get_tracking_db_path()
    if podcasts_db_path is None:
        podcasts_db_path = get_podcasts_db_path()
    os.makedirs(output_dir, exist_ok=True)
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(images_dir, exist_ok=True)
    print(f"正在为提示词：{prompt} 启动增强播客生成")
    try:
        search_results = search_agent_run(prompt)
        if not search_results:
            print(f"警告：未找到提示词 {prompt} 的搜索结果")
            return {"error": "No search results found"}
        print(f"找到 {len(search_results)} 个搜索结果")
        if debug:
            print("搜索结果：", json.dumps(search_results[:2], indent=2))
    except Exception as e:
        print(f"错误：搜索智能体失败：{e}")
        return {"error": f"Search agent failed: {str(e)}"}
    try:
        scraped_results = scrape_agent_run(prompt, search_results)
        if not scraped_results:
            print("警告：无法抓取内容")
            return {"error": "No content could be scraped"}
        confirmed_results = []
        for result in scraped_results:
            if result.get("full_text") and len(result["full_text"].strip()) > 100:
                result["confirmed"] = True
                confirmed_results.append(result)
        if not confirmed_results:
            print("警告：抓取后无高质量内容可用")
            return {"error": "No high-quality content available"}
        print(f"成功抓取 {len(confirmed_results)} 篇高质量文章")
        if debug:
            print("抓取的示例内容：", confirmed_results[0].get("full_text", "")[:200])
    except Exception as e:
        print(f"错误：抓取智能体失败：{e}")
        return {"error": f"Scrape agent failed: {str(e)}"}
    try:
        language_name = get_language_name(language_code)
        podcast_data = script_agent_run(query=prompt, search_results=confirmed_results, language_name=language_name)
        if not podcast_data or not isinstance(podcast_data, dict):
            print("错误：播客脚本生成失败")
            return {"error": "Failed to generate podcast script"}
        if not podcast_data.get("sections"):
            print("错误：生成的播客脚本缺少必要部分")
            return {"error": "Invalid podcast script structure"}
        print(f"生成的脚本包含 {len(podcast_data['sections'])} 个部分")
        if debug:
            print("脚本标题：", podcast_data.get("title", "No title"))
    except Exception as e:
        print(f"错误：脚本智能体失败：{e}")
        return {"error": f"Script agent failed: {str(e)}"}
    banner_filenames = []
    banner_url = None
    try:
        image_query = image_prompt if image_prompt else prompt
        image_result = image_generation_agent_run(image_query, podcast_data)
        if image_result and image_result.get("banner_images"):
            banner_filenames = image_result["banner_images"]
            banner_url = image_result.get("banner_url")
            print(f"已生成 {len(banner_filenames)} 个横幅图像")
        else:
            print("警告：未生成图像")
    except Exception as e:
        print(f"错误：图像生成失败：{e}")
    audio_filename = None
    full_audio_path = None
    try:
        audio_format = convert_script_to_audio_format(podcast_data)
        audio_filename = f"podcast_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
        audio_path = os.path.join(output_dir, "audio", audio_filename)

        class DictPodcastScript:
            def __init__(self, entries):
                self.entries = entries

            def __iter__(self):
                return iter(self.entries)

        script_obj = DictPodcastScript(audio_format["entries"])
        full_audio_path = generate_podcast_audio(
            script=script_obj,
            output_path=audio_path,
            tts_engine=tts_engine,
            language_code=language_code,
        )
        if full_audio_path:
            print(f"生成的播客音频: {full_audio_path}")
        else:
            print("错误：音频生成失败")
            audio_filename = None
    except Exception as e:
        print(f"错误：生成音频时出错：{e}")
        import traceback

        traceback.print_exc()
        audio_filename = None
    try:
        session_state = {
            "generated_script": podcast_data,
            "banner_url": banner_url,
            "banner_images": banner_filenames,
            "audio_url": full_audio_path,
            "tts_engine": tts_engine,
            "selected_language": {"code": language_code, "name": get_language_name(language_code)},
            "podcast_info": {"topic": prompt},
        }
        success, message, podcast_id = _save_podcast_to_database_sync(session_state)
        if success:
            print(f"已存储ID为：{podcast_id} 的播客数据")
        else:
            print(f"错误：保存到数据库失败：{message}")
            podcast_id = 0
    except Exception as e:
        print(f"错误：存储播客数据时出错：{e}")
        podcast_id = 0
    if audio_filename:
        frontend_audio_path = os.path.join(output_dir, audio_filename).replace("\\", "/")
    else:
        frontend_audio_path = None
    if banner_url:
        frontend_banner_path = banner_url.replace("\\", "/")
    else:
        frontend_banner_path = None
    return {
        "podcast_id": podcast_id,
        "title": podcast_data.get("title", "Podcast"),
        "audio_path": frontend_audio_path,
        "banner_path": frontend_banner_path,
        "banner_images": banner_filenames,
        "script": podcast_data,
        "tts_engine": tts_engine,
        "language": language_code,
        "sources_count": len(confirmed_results),
        "processing_stats": {
            "search_results": len(search_results),
            "scraped_results": len(scraped_results),
            "confirmed_results": len(confirmed_results),
            "images_generated": len(banner_filenames),
            "audio_generated": bool(audio_filename),
        },
    }


def generate_podcast_from_config_v2(
    config_id: int,
    openai_api_key: str,
    tracking_db_path: Optional[str] = None,
    podcasts_db_path: Optional[str] = None,
    tasks_db_path: Optional[str] = None,
    output_dir: str = PODCAST_ASSETS_DIR,
    debug: bool = False,
) -> Dict[str, Any]:
    if tracking_db_path is None:
        tracking_db_path = get_tracking_db_path()
    if podcasts_db_path is None:
        podcasts_db_path = get_podcasts_db_path()
    if tasks_db_path is None:
        tasks_db_path = get_tasks_db_path()
    config = get_podcast_config(tasks_db_path, config_id)
    if not config:
        print(f"错误：未找到播客配置：{config_id}")
        return {"error": f"Podcast configuration not found: {config_id}"}
    prompt = config.get("prompt", "")
    time_range_hours = config.get("time_range_hours", 24)
    limit_articles = config.get("limit_articles", 20)
    tts_engine = config.get("tts_engine", "elevenlabs")
    language_code = config.get("language_code", "en")
    podcast_script_prompt = config.get("podcast_script_prompt")
    image_prompt = config.get("image_prompt")
    print(f"正在生成配置增强的播客：{config.get('name', 'Unnamed')}")
    print(f"提示：{prompt}")
    print(f"时间范围：{time_range_hours} 小时")
    print(f"限制：{limit_articles} 篇文章")
    print(f"TTS引擎：{tts_engine}")
    print(f"语言：{language_code}")
    return generate_podcast_from_prompt_v2(
        prompt=prompt,
        openai_api_key=openai_api_key,
        tracking_db_path=tracking_db_path,
        podcasts_db_path=podcasts_db_path,
        output_dir=output_dir,
        tts_engine=tts_engine,
        language_code=language_code,
        podcast_script_prompt=podcast_script_prompt,
        image_prompt=image_prompt,
        debug=debug,
    )


def process_all_active_configs_v2(
    openai_api_key: str,
    tracking_db_path: Optional[str] = None,
    podcasts_db_path: Optional[str] = None,
    tasks_db_path: Optional[str] = None,
    output_dir: str = PODCAST_ASSETS_DIR,
    debug: bool = False,
) -> List[Dict[str, Any]]:
    if tracking_db_path is None:
        tracking_db_path = get_tracking_db_path()
    if podcasts_db_path is None:
        podcasts_db_path = get_podcasts_db_path()
    if tasks_db_path is None:
        tasks_db_path = get_tasks_db_path()
    configs = get_all_podcast_configs(tasks_db_path, active_only=True)
    if not configs:
        print("警告：未找到活跃的播客配置")
        return [{"error": "No active podcast configurations found"}]
    results = []
    total_configs = len(configs)
    print(f"正在使用增强管道处理{total_configs}个活跃播客配置...")
    for i, config in enumerate(configs, 1):
        config_id = config["id"]
        config_name = config["name"]
        print(f"\n[{i}/{total_configs}] 处理播客配置 {config_id}: {config_name}")
        try:
            result = generate_podcast_from_config_v2(
                config_id=config_id,
                openai_api_key=openai_api_key,
                tracking_db_path=tracking_db_path,
                podcasts_db_path=podcasts_db_path,
                tasks_db_path=tasks_db_path,
                output_dir=output_dir,
                debug=debug,
            )
            result["config_id"] = config_id
            result["config_name"] = config_name
            results.append(result)
            if "error" not in result:
                stats = result.get("processing_stats", {})
                print(f"成功 - 播客 ID: {result.get('podcast_id', 'Unknown')}")
                print(f"源: {stats.get('confirmed_results', 0)} 篇文章已处理")
                print(f"图像: {stats.get('images_generated', 0)} 生成")
                print(f"音频：{'Yes' if stats.get('audio_generated') else 'No'}")
            else:
                print(f"失败：{result['error']}")
        except Exception as e:
            print(f"错误：为配置{config_id}生成播客时出错：{e}")
            results.append({"config_id": config_id, "config_name": config_name, "error": str(e)})
    return results


def main():
    openai_api_key = load_api_key()
    tasks_db_path = get_tasks_db_path()
    if not openai_api_key:
        print("错误：未提供 OpenAI API 密钥。请设置 OPENAI_API_KEY 环境变量。")
        return 1
    output_dir = PODCAST_ASSETS_DIR
    debug = False
    print("正在启动增强型基于智能体的播客生成系统")
    print("=" * 60)
    results = process_all_active_configs_v2(
        openai_api_key=openai_api_key,
        tasks_db_path=tasks_db_path,
        output_dir=output_dir,
        debug=debug,
    )
    print("\n" + "=" * 60)
    print("播客生成结果摘要")
    print("=" * 60)
    successful = 0
    failed = 0
    for result in results:
        config_id = result.get("config_id", "Unknown")
        config_name = result.get("config_name", "Unknown")
        if "error" in result:
            print(f"配置 {config_id} ({config_name}): {result['error']}")
            failed += 1
        else:
            podcast_id = result.get("podcast_id", "Unknown")
            stats = result.get("processing_stats", {})
            print(f"配置 {config_id} ({config_name}): 成功")
            print(f"播客 ID：{podcast_id}")
            print(f"源: {stats.get('confirmed_results', 0)} 篇文章")
            print(f"图像: {stats.get('images_generated', 0)} 生成")
            successful += 1
    print("=" * 60)
    print(f"最终统计：{successful} 个成功，{failed} 个失败，共 {len(results)} 个")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    exit(main())
