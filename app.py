            )

    else:
        st.write("방어에 성공한 이벤트가 없습니다.")

    st.markdown("**현재 활성화된 기능**")

    st.write(
        ", ".join(sorted(st.session_state.enabled_controls))
        or "없음"
    )

    if st.button("결과 창으로 돌아가기"):
        st.session_state.page = "result"
        st.rerun()


# --------------------------------------------------
# 메인 화면 이동
# --------------------------------------------------

if st.session_state.page == "home":
    home()

elif st.session_state.page == "attacks":
    attacks_page()

elif st.session_state.page == "guide":
    guide_page()

elif st.session_state.page == "sim":
    sim_page()

elif st.session_state.page == "result":
    result_page()

elif st.session_state.page == "analysis":
    analysis_page()

else:
    st.session_state.page = "home"
    st.rerun()
