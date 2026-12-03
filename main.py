import streamlit as st
st.title("홍태경의 첫 웹앱")
st.write("안녕하세요")

# =====================================
# 5. 화면 전체 이모티콘 효과
# =====================================

if st.session_state.effect == "like":
    st.markdown(
        """
        <div class="fullscreen-effect like-effect">
            <div class="big-emoji">❤️</div>
            <div class="effect-message">최고예요!</div>
        </div>

        <style>
        .fullscreen-effect {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            z-index: 999999;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            animation: disappear 1.5s ease-in-out forwards;
            pointer-events: none;
        }

        .like-effect {
            background: rgba(255, 45, 100, 0.94);
        }

        .big-emoji {
            font-size: 35vw;
            line-height: 1;
            animation: pop 1.5s ease-in-out;
        }

        .effect-message {
            color: white;
            font-size: 45px;
            font-weight: bold;
            margin-top: 20px;
        }

        @keyframes pop {
            0% {
                transform: scale(0.1);
            }
            35% {
                transform: scale(1.2);
            }
            100% {
                transform: scale(1);
            }
        }

        @keyframes disappear {
            0% {
                opacity: 0;
            }
            15% {
                opacity: 1;
            }
            65% {
                opacity: 1;
            }
            100% {
                opacity: 0;
                visibility: hidden;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )

elif st.session_state.effect == "dislike":
    st.markdown(
        """
        <div class="fullscreen-effect dislike-effect">
            <div class="big-emoji">😣</div>
            <div class="effect-message">으악! 별로예요!</div>
        </div>

        <style>
        .fullscreen-effect {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            z-index: 999999;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            animation: disappear 1.5s ease-in-out forwards;
            pointer-events: none;
        }

        .dislike-effect {
            background: rgba(50, 50, 50, 0.94);
        }

        .big-emoji {
            font-size: 35vw;
            line-height: 1;
            animation: pop 1.5s ease-in-out;
        }

        .effect-message {
            color: white;
            font-size: 40px;
            font-weight: bold;
            margin-top: 20px;
        }

        @keyframes pop {
            0% {
                transform: scale(0.1);
            }
            35% {
                transform: scale(1.2);
            }
            100% {
                transform: scale(1);
            }
        }

        @keyframes disappear {
            0% {
                opacity: 0;
            }
            15% {
                opacity: 1;
            }
            65% {
                opacity: 1;
            }
            100% {
                opacity: 0;
                visibility: hidden;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )
