import mysql from "mysql2/promise";

// db.js
export const connect = mysql.createPool({
  host: "localhost",
  port: 3306,
  user: "root",
  password: "",
  database: "dic_film",
  connectionLimit: 10,
  waitForConnections: true,
});
