from langchain.prompts import PromptTemplate
import pandas as pd
from langchain_core.runnables import RunnableParallel, RunnableLambda # Import necessary for LCEL
import random
import streamlit as st
import helpers.help_func as hf
from PIL import Image



# --- Load the dataset ---
csv_file_path = 'data/tarots.csv'
try:
    # Read CSV file
    df = pd.read_csv(csv_file_path, sep=';', encoding='latin1')
    print(f"CSV数据集加载成功：{csv_file_path}。行数：{len(df)}")
    
    # Clean and normalize column names
    df.columns = df.columns.str.strip().str.lower()
    
    # Debug: Show column details
    print("\n清理后的详细信息：")
    for col in df.columns:
        print(f"列：'{col}'（长度：{len(col)}）")
    
    # Define required columns (in lowercase)
    required_columns = ['card', 'upright', 'reversed', 'symbolism']
    
    # Verify all required columns are present
    available_columns = set(df.columns)
    missing_columns = [col for col in required_columns if col not in available_columns]
    
    if missing_columns:
        raise ValueError(
            f"CSV 文件中缺少列：{', '.join(missing_columns)}\n"
            f"可用列：{', '.join(available_columns)}"
        )
    
    # Create card meanings dictionary with cleaned data
    card_meanings = {}
    for _, row in df.iterrows():
        card_name = row['card'].strip()
        card_meanings[card_name] = {
            'upright': str(row['upright']).strip() if pd.notna(row['upright']) else '',
            'reversed': str(row['reversed']).strip() if pd.notna(row['reversed']) else '',
            'symbolism': str(row['symbolism']).strip() if pd.notna(row['symbolism']) else ''
        }
    
    print(f"\n知识库已创建，包含 {len(card_meanings)} 张卡片、含义和象征意义。")
    
except FileNotFoundError:
    print(f"错误：未找到CSV文件：{csv_file_path}")
    raise
except ValueError as e:
    print(f"验证错误：{str(e)}")
    raise
except Exception as e:
    print(f"意外错误: {str(e)}")
    raise



# --- Define the Prompt Template ---
prompt_analysis = PromptTemplate.from_template("""
Analyze the following tarot cards, based on the meanings provided (also considering if they are reversed):
{card_details}
Pay attention to these aspects:
- Provide a detailed analysis of the meaning of each card (upright or reversed).
- Then offer a general interpretation of the answer based on the cards, linking it to the context: {context}.
- Be mystical and provide information on the interpretation related to the symbolism of the cards, based on the specific column: {symbolism}.
- At the end of the reading, always offer advice to improve or address the situation. Also, base it on your knowledge of psychology.
""")
print("\n提示模板 'prompt_analysis' 已定义。")

# --- Create the LangChain Chain ---
analyzer = (
    RunnableParallel(
        cards=lambda x: x['cards'],
        context=lambda x: x['context']
    )
    | (lambda x: hf.prepare_prompt_input(x, card_meanings))
    | prompt_analysis
    | hf.llm
)


# --- Frontend Streamlit ---
st.set_page_config(
    page_title="🔮 互动塔罗占卜",
    page_icon="🃏",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.title("🔮 互动塔罗占卜")
st.markdown("欢迎来到您的个性化塔罗占卜！")
st.markdown("---")

num_cards = st.selectbox("🃏 请选择您的占卜卡数量（3张用于更聚焦的答案，7张用于更全面的概述）", [3, 5, 7])
context_question = st.text_area("✍️ 请在此输入您的上下文或问题。您可以使用自然语言表达。", height=100)

if st.button("✨ 点亮你的道路：绘制并分析卡片。"):
    if not context_question:
        st.warning("为了更精确的读取，请输入您的上下文或问题。")
    else:
        try:
            card_names_in_dataset = df['card'].unique().tolist()
            drawn_cards_list = hf.generate_random_draw(num_cards, card_names_in_dataset)
            st.subheader("✨ 你的卡片揭示了：")
            st.markdown("---")

            cols = st.columns(len(drawn_cards_list))
            for i, card_info in enumerate(drawn_cards_list):
                with cols[i]:
                    # The card_info['name'] from data/tarots.csv is now the direct image filename e.g., "00-thefool.jpg"
                    image_filename = card_info['name']
                    image_path = f"images/{image_filename}"
                    reversed_label = "(R)" if 'is_reversed' in card_info else ""
                    caption = f"{card_info['name']} {reversed_label}"

                    try:
                        img = Image.open(image_path)
                        if card_info.get('is_reversed', False):
                            img = img.rotate(180)
                        st.image(img, caption=caption, width=150)
                    except FileNotFoundError:
                        st.info(f"符号：{card_info['name']} {reversed_label}（图像未在 {image_path} 找到）")

            st.markdown("---")
            with st.spinner("🔮 揭示含义..."):
                analysis_result = analyzer.invoke({"cards": drawn_cards_list, "context": context_question})
                st.subheader("📜 解释：")
                st.write(analysis_result.content)

        except Exception as e:
            st.error(f"发生错误: {e}")
            st.error(f"错误详情: {e}")

st.markdown("---")
st.info("记住，卡片提供洞察和反思；你的未来掌握在自己手中。")