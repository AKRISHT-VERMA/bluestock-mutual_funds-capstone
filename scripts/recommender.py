
import pandas as pd
import sqlite3

def recommend_funds(conn, risk_appetite):
    if risk_appetite not in ["Low", "Moderate", "High"]:
        raise ValueError("Risk appetite must be Low, Moderate, or High.")

    recommendations = pd.read_sql_query(
        """
        SELECT scheme_name, fund_house, risk_grade, sharpe_ratio
        FROM fact_performance
        WHERE risk_grade = ?
        ORDER BY sharpe_ratio DESC
        LIMIT 3
        """,
        conn,
        params=(risk_appetite,)
    )

    return recommendations
