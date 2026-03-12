function joinNow() {
    alert("Welcome to Black Bull Gym! 💪\nOur team will contact you soon.");
}

// Smooth Scroll Effect (Optional if you add links later)
document.querySelectorAll("a").forEach(anchor => {
    anchor.addEventListener("click", function(e) {
        if (this.getAttribute("href").startsWith("#")) {
            e.preventDefault();
            document.querySelector(this.getAttribute("href"))
                .scrollIntoView({
                    behavior: "smooth"
                });
        }
    });
});