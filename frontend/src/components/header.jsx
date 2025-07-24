import { Link } from "react-router-dom";
import "./header.css";

function Header() {
  return (
    <div id="header-container">
      <Link to="/"><button><h1>Deliveroo</h1></button></Link>
    <nav className="header-nav-buttons">
      <Link to="/"><button>Home</button></Link>
      <Link to="/sign-up"><button>Sign up</button></Link>
      <Link to="/login"><button>Login</button></Link>
      <Link to="/create-parcel"><button>Create Parcel</button></Link>
    </nav>
  </div>
  );
}

export default Header;
