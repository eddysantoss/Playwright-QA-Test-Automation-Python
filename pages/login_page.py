class LoginPage:
    """Page Object representing the login page."""
    
    def __init__(self, page):
        """
        Initialize the LoginPage object.
        
        """  
        self.page = page
        self.username_input = "input[name='username']"
        self.password_input = "input[name='password']"
        self.login_button = "button[type='submit']"
        self.error_message = ".alert-danger"

    def navigate(self, url):
        self.page.goto(url)
        self.page.wait_for_selector(self.username_input)

    def login(self, username, password):
        self.page.fill(self.username_input, username)
        self.page.fill(self.password_input, password)
        self.page.click(self.login_button)

    def is_login_successful(self):
        return self.page.locator("text=Invoice List").is_visible()

    def get_error_message(self):
        return self.page.inner_text(self.error_message)