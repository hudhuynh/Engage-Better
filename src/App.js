import { BrowserRouter, Routes, Route } from "react-router-dom";
import ChatWrapper from "./components/ChatWrapper.tsx";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<ChatWrapper />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;