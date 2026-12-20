
-- ==========================================
-- 70MJP CreditScore
-- Credit Scoring Simulation Engine
-- ==========================================


-- 1. USER PROFILE

WITH user_profile AS (

    SELECT

        :salary AS salary,
        :rent AS rent,
        :bills AS bills,
        :employment AS employment,

        :has_credit AS has_credit,
        :monthly_debt AS monthly_debt,
        :card_balance AS card_balance,
        :credit_limit AS credit_limit,

        :credit_history AS credit_history,
        :credit_applications AS credit_applications,
        :bank_accounts AS bank_accounts,

        :total_payments AS total_payments,
        :missed_payments AS missed_payments,
        :adverse_records AS adverse_records,

        :address_years AS address_years,
        :electoral AS electoral

),


-- 2. CREDIT METRICS

credit_metrics AS (

    SELECT
        *,

        -- Replace with analytical calculations

        60.0 AS credit_utilisation,
        95.83 AS on_time_payment_ratio

    FROM user_profile

),


-- 3. FINANCIAL AFFORDABILITY

affordability AS (

    SELECT
        *,

        -- Replace with affordability calculations

        1350 AS disposable_income,
        8.93 AS debt_to_income

    FROM credit_metrics

),


-- 4. PAYMENT & REPAYMENT HISTORY

payment_scoring AS (

    SELECT
        *,

        -- Maximum proposed points: 165

        120 AS payment_points

    FROM affordability

),


-- 5. DEFAULTS & CCJs

adverse_scoring AS (

    SELECT
        *,

        -- Maximum proposed points: 110

        110 AS adverse_points

    FROM payment_scoring

),


-- 6. CREDIT UTILISATION

utilisation_scoring AS (

    SELECT
        *,

        -- Maximum proposed points: 110

        55 AS utilisation_points

    FROM adverse_scoring

),


-- 7. CREDIT HISTORY

history_scoring AS (

    SELECT
        *,

        -- Maximum proposed points: 55

        35 AS history_points

    FROM utilisation_scoring

),


-- 8. CREDIT APPLICATIONS

application_scoring AS (

    SELECT
        *,

        -- Maximum proposed points: 55

        30 AS application_points

    FROM history_scoring

),


-- 9. ELECTORAL REGISTRATION

electoral_scoring AS (

    SELECT
        *,

        -- Maximum proposed points: 27.5

        20 AS electoral_points

    FROM application_scoring

),


-- 10. ADDRESS STABILITY

address_scoring AS (

    SELECT
        *,

        -- Maximum proposed points: 27.5

        15 AS address_points

    FROM electoral_scoring

),


-- 11. FINAL CREDIT SCORE

final_score AS (

    SELECT
        *,

        -- Replace with weighted scoring logic

        615 AS baseline_score,
        685 AS credit_score

    FROM address_scoring

),


-- 12. CREDIT CLASSIFICATION

credit_classification AS (

    SELECT
        *,

        -- Replace with classification rules

        'Good' AS credit_rating,

        credit_score - baseline_score
            AS score_change

    FROM final_score

),


-- 13. PERSONALISED RECOMMENDATIONS

recommendations AS (

    SELECT
        *,

        -- Replace with conditional recommendations

        'Explore reducing revolving credit balances.'
            AS utilisation_insight,

        'Maintain consistent and timely repayments.'
            AS payment_insight,

        'Avoid unnecessary credit applications.'
            AS application_insight,

        'Review monthly income and financial commitments.'
            AS affordability_insight

    FROM credit_classification

)


-- 14. FINAL OUTPUT

SELECT *

FROM recommendations;

