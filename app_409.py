import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.font_manager as fm
import platform
import os


# --- 한글 폰트 설정 (가장 안전한 방식) ---
def set_korean_font():
    plt.rcParams['axes.unicode_minus'] = False  # 마이너스 깨짐 방지

    if platform.system() == 'Linux':
        # Streamlit Cloud 환경
        path = '/usr/share/fonts/truetype/nanum/NanumGothic.ttf'
        if os.path.exists(path):
            font_prop = fm.FontProperties(fname=path)
            plt.rc('font', family=font_prop.get_name())
    elif platform.system() == 'Windows':
        # 윈도우 환경
        plt.rc('font', family='Malgun Gothic')
    elif platform.system() == 'Darwin':
        # 맥 환경
        plt.rc('font', family='AppleGothic')


set_korean_font()

st.title("4.2.2의 산점도 활용하기")

uploaded_file = st.file_uploader("CSV 파일을 업로드하세요.", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    cols = df.columns.tolist()

    st.subheader("시각화 옵션 설정")

    col1, col2 = st.columns(2)
    with col1:
        x_axis = st.selectbox("X축(설명 변수)", options=cols, index=cols.index('공부시간') if '공부시간' in cols else 0)
    with col2:
        y_axis = st.selectbox("Y축(반응 변수)", options=cols, index=cols.index('점수') if '점수' in cols else 0)

    # 과목/전공 컬럼 자동 추천
    default_cat = 0
    for i, col in enumerate(cols):
        if col in ['전공', '과목', '그룹']:
            default_cat = i + 1
            break

    cat_col = st.selectbox("색상으로 구분할 범주 컬럼", options=[None] + cols, index=default_cat)
    show_regression = st.checkbox("추세선(회귀선) 표시", value=True)

    st.divider()

    try:
        # 데이터 수치 변환
        df[x_axis] = pd.to_numeric(df[x_axis], errors='coerce')
        df[y_axis] = pd.to_numeric(df[y_axis], errors='coerce')
        plot_df = df.dropna(subset=[x_axis, y_axis])

        fig, ax = plt.subplots(figsize=(10, 6))

        if cat_col and cat_col != "None":
            sns.scatterplot(data=plot_df, x=x_axis, y=y_axis, hue=cat_col, s=120,
                            palette='bright', edgecolors='white', alpha=0.9, ax=ax)
            ax.legend(title=cat_col, bbox_to_anchor=(1.02, 1), loc='upper left')
        else:
            sns.scatterplot(data=plot_df, x=x_axis, y=y_axis, s=100, ax=ax, color='#1f77b4')

        if show_regression:
            sns.regplot(data=plot_df, x=x_axis, y=y_axis, scatter=False, color='red', ax=ax)

        ax.set_title(f"[{x_axis}]와 [{y_axis}]의 관계 분석", fontsize=15, pad=20)
        ax.set_xlabel(x_axis)
        ax.set_ylabel(y_axis)
        ax.grid(True, linestyle='--', alpha=0.5)

        st.pyplot(fig)

    except Exception as e:
        st.error(f"시각화 중 오류 발생: {e}")
else:
    st.info("CSV 파일을 업로드하면 설정창이 나타납니다.")