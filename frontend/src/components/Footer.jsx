function Footer() {
  const year = new Date().getFullYear();

  return (
    <footer className="footer">
      <div className="footer-content">
        <p>
          © {year} ClimateTwin-Bharat. All rights reserved.
        </p>

        <p>
          AI-powered climate intelligence platform for
          monitoring environmental risks and resilience.
        </p>
      </div>
    </footer>
  );
}

export default Footer;