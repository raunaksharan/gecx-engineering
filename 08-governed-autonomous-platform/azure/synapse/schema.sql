CREATE SCHEMA gecx;
GO

CREATE TABLE gecx.recommendations
(
    customer_id        VARCHAR(64)    NOT NULL,
    recommendation_id  VARCHAR(64)    NOT NULL,
    product_id         VARCHAR(128)   NOT NULL,
    confidence          DECIMAL(5,4)  NULL,
    reason              VARCHAR(1000) NULL,
    model_version       VARCHAR(64)   NOT NULL,
    prompt_version      VARCHAR(64)   NOT NULL,
    created_at          DATETIME2     NOT NULL
);
GO
