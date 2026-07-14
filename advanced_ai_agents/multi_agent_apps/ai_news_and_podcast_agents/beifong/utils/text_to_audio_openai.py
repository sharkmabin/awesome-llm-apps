import os
from typing import List, Optional, Tuple, Dict, Any
import tempfile
import numpy as np
import soundfile as sf
from openai import OpenAI
from utils.load_api_keys import load_api_key

OPENAI_VOICES = {1: "alloy", 2: "echo", 3: "fable", 4: "onyx", 5: "nova", 6: "shimmer"}
DEFAULT_VOICE_MAP = {1: "alloy", 2: "nova"}
TEXT_TO_SPEECH_MODEL = "gpt-4o-mini-tts"


def create_silence_audio(silence_duration: float, sampling_rate: int) -> np.ndarray:
    if sampling_rate <= 0:
        print(f"警告：静音生成的采样率无效（{sampling_rate}）")
        return np.zeros(0, dtype=np.float32)
    return np.zeros(int(sampling_rate * silence_duration), dtype=np.float32)


def combine_audio_segments(audio_segments: List[np.ndarray], silence_duration: float, sampling_rate: int) -> np.ndarray:
    if not audio_segments:
        return np.zeros(0, dtype=np.float32)
    silence = create_silence_audio(silence_duration, sampling_rate)
    combined_segments = []
    for i, segment in enumerate(audio_segments):
        combined_segments.append(segment)
        if i < len(audio_segments) - 1:
            combined_segments.append(silence)
    combined = np.concatenate(combined_segments)
    max_amp = np.max(np.abs(combined))
    if max_amp > 0:
        combined = combined / max_amp * 0.95
    return combined


def text_to_speech_openai(
    client: OpenAI,
    text: str,
    speaker_id: int,
    voice_map: Dict[int, str] = None,
    model: str = TEXT_TO_SPEECH_MODEL,
) -> Optional[Tuple[np.ndarray, int]]:
    if not text.strip():
        print("警告：提供了空文本，跳过 TTS 生成")
        return None
    voice_map = voice_map or DEFAULT_VOICE_MAP
    voice = voice_map.get(speaker_id)
    if not voice:
        if speaker_id in OPENAI_VOICES:
            voice = OPENAI_VOICES[speaker_id]
        else:
            voice = next(iter(voice_map.values()), "alloy")
        print(f"警告：发音人 {speaker_id} 没有语音映射，使用 {voice}")
    try:
        print(f"INFO: 为发音人 {speaker_id} 生成 TTS，使用声音 '{voice}'")
        response = client.audio.speech.create(
            model=model,
            voice=voice,
            input=text,
            response_format="mp3",
        )
        audio_data = response.content
        if not audio_data:
            print("错误：OpenAI TTS 返回空响应")
            return None
        print(f"INFO: 从 OpenAI TTS 接收 {len(audio_data)} 字节数据")
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:
            temp_path = temp_file.name
            temp_file.write(audio_data)
        try:
            from pydub import AudioSegment

            audio_segment = AudioSegment.from_mp3(temp_path)
            channels = audio_segment.channels
            sample_width = audio_segment.sample_width
            frame_rate = audio_segment.frame_rate
            samples = np.array(audio_segment.get_array_of_samples())
            if channels == 2:
                samples = samples.reshape(-1, 2).mean(axis=1)
            max_possible_value = float(2 ** (8 * sample_width - 1))
            samples = samples.astype(np.float32) / max_possible_value
            os.unlink(temp_path)
            return samples, frame_rate
        except ImportError:
            print("警告：未找到 Pydub，回退到 soundfile")
        except Exception as e:
            print(f"错误：Pydub 处理失败：{e}")
        try:
            audio_np, samplerate = sf.read(temp_path)
            os.unlink(temp_path)
            return audio_np, samplerate
        except Exception as e:
            print(f"错误：使用 soundfile 处理音频失败：{e}")
            try:
                from pydub import AudioSegment

                sound = AudioSegment.from_mp3(temp_path)
                wav_path = temp_path.replace(".mp3", ".wav")
                sound.export(wav_path, format="wav")
                audio_np, samplerate = sf.read(wav_path)
                os.unlink(temp_path)
                os.unlink(wav_path)
                return audio_np, samplerate
            except Exception as e:
                print(f"错误：所有音频处理方法都失败了：{e}")
        if os.path.exists(temp_path):
            os.unlink(temp_path)
        return None

    except Exception as e:
        print(f"错误：OpenAI TTS API 错误：{e}")
        import traceback

        traceback.print_exc()
        return None


def create_podcast(
    script: Any,
    output_path: str,
    silence_duration: float = 0.7,
    sampling_rate: int = 24000,
    lang_code: str = "en",
    model: str = TEXT_TO_SPEECH_MODEL,
    voice_map: Dict[int, str] = None,
    api_key: str = None,
) -> Optional[str]:
    try:
        if not api_key:
            api_key = load_api_key()
            if not api_key:
                print("错误：未提供 OpenAI API 密钥")
                return None
        client = OpenAI(api_key=api_key)
        print("INFO: OpenAI 客户端已初始化")
    except Exception as e:
        print(f"错误：OpenAI 客户端初始化失败：{e}")
        return None
    output_path = os.path.abspath(output_path)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    if voice_map is None:
        voice_map = DEFAULT_VOICE_MAP.copy()
    model_to_use = model
    if model == "tts-1" and lang_code == "en":
        model_to_use = "tts-1-hd"
        print(f"INFO: 正在使用高清TTS模型进行英语合成: {model_to_use}")
    generated_segments = []
    sampling_rate_detected = None
    entries = script.entries if hasattr(script, "entries") else script
    print(f"INFO: 正在处理 {len(entries)} 个脚本条目")
    for i, entry in enumerate(entries):
        if hasattr(entry, "speaker"):
            speaker_id = entry.speaker
            entry_text = entry.text
        else:
            speaker_id = entry["speaker"]
            entry_text = entry["text"]
        print(f"INFO: 正在处理条目 {i + 1}/{len(entries)}: 发音人 {speaker_id}")
        result = text_to_speech_openai(
            client=client,
            text=entry_text,
            speaker_id=speaker_id,
            voice_map=voice_map,
            model=model_to_use,
        )
        if result:
            segment_audio, segment_rate = result
            if sampling_rate_detected is None:
                sampling_rate_detected = segment_rate
                print(f"INFO: 正在使用采样率: {sampling_rate_detected} Hz")
            elif sampling_rate_detected != segment_rate:
                print(f"警告：采样率不匹配：{sampling_rate_detected} vs {segment_rate}")
                try:
                    import librosa

                    segment_audio = librosa.resample(segment_audio, orig_sr=segment_rate, target_sr=sampling_rate_detected)
                    print(f"INFO: 重采样至 {sampling_rate_detected} Hz")
                except ImportError:
                    sampling_rate_detected = segment_rate
                    print(f"警告：Librosa 不可用于重采样，使用 {segment_rate} Hz")
                except Exception as e:
                    print(f"错误：重采样失败：{e}")
            generated_segments.append(segment_audio)
        else:
            print(f"警告：为条目 {i + 1} 生成音频失败")
    if not generated_segments:
        print("错误：未生成音频片段")
        return None
    if sampling_rate_detected is None:
        print("错误：无法确定采样率")
        return None
    print(f"INFO: 正在合并 {len(generated_segments)} 个音频片段")
    full_audio = combine_audio_segments(generated_segments, silence_duration, sampling_rate_detected)
    if full_audio.size == 0:
        print("错误：合并的音频为空")
        return None
    print(f"INFO: 正在将音频写入 {output_path}")
    try:
        sf.write(output_path, full_audio, sampling_rate_detected)
    except Exception as e:
        print(f"错误：写入音频文件失败：{e}")
        return None
    if os.path.exists(output_path):
        file_size = os.path.getsize(output_path)
        print(f"INFO: 音频文件已创建：{output_path} ({file_size / 1024:.1f} KB)")
        return output_path
    else:
        print(f"错误：在{output_path}创建音频文件失败")
        return None
