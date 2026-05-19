import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Streamlit 作业示例",
    page_icon="📊",
    layout="centered"
)

st.title("我的 Streamlit 项目")
st.write("这是一个可以直接部署到 Streamlit Community Cloud 的示例应用。")

st.header("1. 输入信息")
name = st.text_input("请输入你的姓名：")
if name:
    st.success(f"你好，{name}！欢迎使用 Streamlit。")

st.header("2. 示例数据")
data = pd.DataFrame({
    "类别": ["A", "B", "C", "D"],
    "数值": [10, 25, 18, 30]
})

st.dataframe(data)

st.header("3. 图表展示")
st.bar_chart(data.set_index("类别"))

st.header("4. 项目说明")
st.markdown("""
你可以把这个文件改成自己的项目内容，例如：
- 数据分析展示
- 机器学习预测
- 问卷结果可视化
- 交互式小工具
""")
