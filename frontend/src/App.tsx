import { BrowserRouter, Route, Routes } from "react-router";
import Home from "./Home";
import Upload from "./Upload";
import Room from "./Room";
import Duels from "./Duels";
import Nav from "./Nav";
import Leaderboard from "./Leaderboard";
import BossRaid from "./BossRaid";
import Profile from "./Profile";
import Coach from "./Coach";

function App() {
  return (
    <BrowserRouter>
      <Nav />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/coach" element={<Coach />} />
        <Route path="/upload" element={<Upload />} />
        <Route path="/room/:deckId" element={<Room />} />
        <Route path="/duels" element={<Duels />} />
        <Route path="/leaderboard" element={<Leaderboard />} />
        <Route path="/boss-raids" element={<BossRaid />} />
        <Route path="/u/:uid" element={<Profile />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
