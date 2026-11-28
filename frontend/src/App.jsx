import { useEffect, useState } from "react";

const votingApiUrl = import.meta.env.VITE_VOTING_API_URL;
const resultsApiUrl = import.meta.env.VITE_RESULTS_API_URL;

function App() {
  const [candidates, setCandidates] = useState([]);
  const [results, setResults] = useState([]);
  const [selectedCandidate, setSelectedCandidate] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [voting, setVoting] = useState(false);

  async function loadData() {
    setLoading(true);
    setError("");

    try {
      const [candidatesResponse, resultsResponse] = await Promise.all([
        fetch(`${votingApiUrl}/candidates`),
        fetch(`${resultsApiUrl}/results`),
      ]);

      if (!candidatesResponse.ok) {
        throw new Error("Could not load candidates.");
      }

      if (!resultsResponse.ok) {
        throw new Error("Could not load results.");
      }

      const candidatesData = await candidatesResponse.json();
      const resultsData = await resultsResponse.json();

      setCandidates(candidatesData);
      setResults(resultsData);
    } catch (err) {
      setError(err.message || "Backend unavailable.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadData();
  }, []);

  async function castVote(event) {
    event.preventDefault();
    setMessage("");
    setError("");

    if (!selectedCandidate) {
      setError("Please select a candidate.");
      return;
    }

    setVoting(true);

    try {
      const response = await fetch(`${votingApiUrl}/votes`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          candidate_id: Number(selectedCandidate),
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not cast vote.");
      }

      setMessage("Vote cast successfully!");
      setSelectedCandidate("");

      const resultsResponse = await fetch(`${resultsApiUrl}/results`);

      if (!resultsResponse.ok) {
        throw new Error("Vote was saved, but results could not be refreshed.");
      }

      setResults(await resultsResponse.json());
    } catch (err) {
      setError(err.message || "Backend unavailable.");
    } finally {
      setVoting(false);
    }
  }

  return (
    <main className="page">
      <div className="card">
        <h1>Kubernetes Voting App</h1>
        <p className="subtitle">Choose a candidate and cast your vote.</p>

        {loading ? (
          <p>Loading...</p>
        ) : (
          <>
            <form onSubmit={castVote}>
              <div className="candidate-list">
                {candidates.map((candidate) => (
                  <label className="candidate" key={candidate.id}>
                    <input
                      type="radio"
                      name="candidate"
                      value={candidate.id}
                      checked={selectedCandidate === String(candidate.id)}
                      onChange={(event) =>
                        setSelectedCandidate(event.target.value)
                      }
                    />
                    <span>{candidate.name}</span>
                  </label>
                ))}
              </div>

              <button type="submit" disabled={voting}>
                {voting ? "Casting Vote..." : "Cast Vote"}
              </button>
            </form>

            {message && <p className="success">{message}</p>}
            {error && <p className="error">{error}</p>}

            <section className="results">
              <h2>Results</h2>
              {results.length === 0 ? (
                <p>No results available.</p>
              ) : (
                <ul>
                  {results.map((result) => (
                    <li key={result.candidate_id}>
                      <span>{result.candidate_name}</span>
                      <strong>{result.vote_count} votes</strong>
                    </li>
                  ))}
                </ul>
              )}
            </section>
          </>
        )}
      </div>
    </main>
  );
}

export default App;
