"""Additional FRED economic and financial indicator datasets."""

from __future__ import annotations

import pandas as pd

from scripts.downloaders.macro import _fred_series
from scripts.lib.base import DatasetDownloader


class FredIndicatorDownloader(DatasetDownloader):
    category = "macro"
    license_info = "See the source and release information on the FRED series page for usage terms."
    series_id: str
    value_column: str

    @property
    def source(self) -> str:
        return f"FRED: https://fred.stlouisfed.org/series/{self.series_id}"

    def fetch(self) -> pd.DataFrame:
        data = _fred_series(self.series_id, self.value_column)
        if data.empty:
            raise RuntimeError(f"No observations returned for FRED series {self.series_id}")
        return data


class MortgageRateDownloader(FredIndicatorDownloader):
    name = "us-30-year-mortgage-rate"
    description = "Weekly US 30-year fixed-rate mortgage average, in percent."
    series_id = "MORTGAGE30US"
    value_column = "mortgage_rate_pct"


class HousePriceIndexDownloader(FredIndicatorDownloader):
    name = "us-house-price-index"
    description = "Monthly S&P CoreLogic Case-Shiller US National Home Price Index."
    series_id = "CSUSHPINSA"
    value_column = "house_price_index"


class HousingStartsDownloader(FredIndicatorDownloader):
    name = "us-housing-starts"
    description = "Monthly US privately owned housing starts, thousands of units at a seasonally adjusted annual rate."
    series_id = "HOUST"
    value_column = "housing_starts_thousands"


class RetailSalesDownloader(FredIndicatorDownloader):
    name = "us-retail-sales"
    description = "Monthly US retail and food services sales, seasonally adjusted, in millions of dollars."
    series_id = "RSAFS"
    value_column = "retail_sales_millions"


class ConsumerSentimentDownloader(FredIndicatorDownloader):
    name = "us-consumer-sentiment"
    description = "Monthly University of Michigan consumer sentiment index."
    series_id = "UMCSENT"
    value_column = "consumer_sentiment"


class InitialJoblessClaimsDownloader(FredIndicatorDownloader):
    name = "us-initial-jobless-claims"
    description = "Weekly seasonally adjusted US initial unemployment insurance claims."
    series_id = "ICSA"
    value_column = "initial_claims"


class JobOpeningsDownloader(FredIndicatorDownloader):
    name = "us-job-openings"
    description = "Monthly US job openings, seasonally adjusted, in thousands."
    series_id = "JTSJOL"
    value_column = "job_openings_thousands"


class LaborParticipationDownloader(FredIndicatorDownloader):
    name = "us-labor-force-participation"
    description = "Monthly US civilian labor force participation rate, seasonally adjusted, in percent."
    series_id = "CIVPART"
    value_column = "participation_rate_pct"


class HourlyEarningsDownloader(FredIndicatorDownloader):
    name = "us-average-hourly-earnings"
    description = "Monthly US average hourly earnings of private employees, seasonally adjusted, in dollars."
    series_id = "CES0500000003"
    value_column = "hourly_earnings_dollars"


class PcePriceIndexDownloader(FredIndicatorDownloader):
    name = "us-pce-price-index"
    description = "Monthly US personal consumption expenditures price index, seasonally adjusted."
    series_id = "PCEPI"
    value_column = "pce_price_index"


class ProducerPriceIndexDownloader(FredIndicatorDownloader):
    name = "us-producer-price-index"
    series_id = "PPIACO"
    description = "Monthly US producer price index for all commodities, not seasonally adjusted."
    value_column = "producer_price_index"


class BreakevenInflationDownloader(FredIndicatorDownloader):
    name = "us-10-year-breakeven-inflation"
    description = "Daily 10-year breakeven inflation rate, in percent."
    series_id = "T10YIE"
    value_column = "breakeven_inflation_pct"


class TreasurySpreadDownloader(FredIndicatorDownloader):
    name = "us-treasury-10y-2y-spread"
    description = "Daily 10-year minus 2-year US Treasury constant maturity yield spread, in percentage points."
    series_id = "T10Y2Y"
    value_column = "treasury_spread_pct_points"


class HighYieldSpreadDownloader(FredIndicatorDownloader):
    name = "us-high-yield-credit-spread"
    description = "Daily ICE BofA US high yield option-adjusted spread, in percentage points."
    series_id = "BAMLH0A0HYM2"
    value_column = "high_yield_spread_pct_points"


class FinancialConditionsDownloader(FredIndicatorDownloader):
    name = "chicago-financial-conditions-index"
    description = "Weekly Chicago Fed National Financial Conditions Index."
    series_id = "NFCI"
    value_column = "financial_conditions_index"


FRED_INDICATOR_DOWNLOADERS = [
    MortgageRateDownloader,
    HousePriceIndexDownloader,
    HousingStartsDownloader,
    RetailSalesDownloader,
    ConsumerSentimentDownloader,
    InitialJoblessClaimsDownloader,
    JobOpeningsDownloader,
    LaborParticipationDownloader,
    HourlyEarningsDownloader,
    PcePriceIndexDownloader,
    ProducerPriceIndexDownloader,
    BreakevenInflationDownloader,
    TreasurySpreadDownloader,
    HighYieldSpreadDownloader,
    FinancialConditionsDownloader,
]
