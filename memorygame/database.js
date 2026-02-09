const sqlite3 = require('sqlite3').verbose();
const db = new sqlite3.Database('gameResults.db');

// Initialize database tables
db.serialize(() => {
    db.run(`CREATE TABLE IF NOT EXISTS game_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        player_name TEXT,
        difficulty TEXT,
        theme TEXT,
        time INTEGER,
        moves INTEGER,
        level TEXT,
        completed_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )`);
});

// Save game result
function saveGameResult(result) {
    const stmt = db.prepare(`
        INSERT INTO game_results (player_name, difficulty, theme, time, moves, level)
        VALUES (?, ?, ?, ?, ?, ?)
    `);
    
    stmt.run(
        result.playerName,
        result.difficulty,
        result.theme,
        result.time,
        result.moves,
        result.level
    );
    stmt.finalize();
}

// Get all results
function getGameResults(callback) {
    db.all("SELECT * FROM game_results ORDER BY time ASC", callback);
}

// Get results by difficulty
function getResultsByDifficulty(difficulty, callback) {
    db.all(
        "SELECT * FROM game_results WHERE difficulty = ? ORDER BY time ASC LIMIT 10",
        [difficulty],
        callback
    );
}

module.exports = {
    saveGameResult,
    getGameResults,
    getResultsByDifficulty
};
