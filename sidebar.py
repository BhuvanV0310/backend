import streamlit as st

def render_sidebar(user):
    st.sidebar.markdown(
        """
<style>
.sidebar-header {
    font-size: 1.3rem;
    font-weight: bold;
    margin-bottom: 0.5em;
}
.sidebar-avatar {
    display: flex;
    align-items: center;
    margin-bottom: 1em;
}
.sidebar-avatar img {
    border-radius: 50%;
    width: 48px;
    height: 48px;
    margin-right: 1em;
}
.sidebar-logout {
    background-color: #e74c3c;
    color: white;
    border: none;
    border-radius: 5px;
    padding: 0.5em 1.2em;
    font-size: 1em;
    cursor: pointer;
    margin-top: 1em;
}
.sidebar-section {
    margin-bottom: 1.2em;
}
.sidebar-sub {
    margin-left: 1em;
    font-size: 0.98em;
    color: #444;
}
</style>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.markdown(f"""
        <div class='sidebar-header'>Company Portal</div>
        <div class='sidebar-avatar'>
            <img src='https://ui-avatars.com/api/?name={user['organization_name'].replace(' ', '+')}&background=0D8ABC&color=fff' alt='avatar'>
            <div>
                <b>{user['organization_name']}</b><br>
                <span style='font-size:0.9em;color:#888;'>{user['contact_email']}</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.sidebar.markdown("<hr>", unsafe_allow_html=True)

    # Navigation
    if 'page' not in st.session_state:
        st.session_state.page = 'Dashboard'

    def nav_button(label, page_name):
        if st.sidebar.button(label, key=page_name):
            st.session_state.page = page_name
            st.experimental_rerun()

    # Dashboard
    nav_button('Dashboard', 'Dashboard')

    # Branch Management
    with st.sidebar.expander('Branch Management', expanded=False):
        nav_button('Add Branch', 'Add Branch')
        nav_button('List Branch', 'List Branch')
        nav_button('Edit Branch', 'Edit Branch')
    # Payment History
    with st.sidebar.expander('Payment History', expanded=False):
        nav_button('List Payments', 'List Payments')
        nav_button('Pending Payments', 'Pending Payments')
        nav_button('Cancelled Payments', 'Cancelled Payments')
        nav_button('Cancelled Payments', 'Cancelled Payments')

    if st.sidebar.button("Logout", key="logout", help="Log out of your account"):
        st.session_state.user = None
        st.experimental_rerun()
