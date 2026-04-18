from tax_rules.base import TaxRuleProvider


class CountryTaxRuleProvider(TaxRuleProvider):
    @classmethod
    def country_code(cls) -> str:
        return 'XX'

    @classmethod
    def supported_regimes(cls) -> list[str]:
        return ['auto']

    def assess(
        self,
        annual_income: float,
        annual_expenses: float,
        dependents: int = 0,
        regime: str = 'auto',
        **kwargs,
    ) -> dict:
        annual_income = max(0.0, float(annual_income or 0.0))
        annual_expenses = max(0.0, float(annual_expenses or 0.0))
        dependents = max(0, int(dependents or 0))

        taxable_base = max(0.0, annual_income - annual_expenses)
        tax_estimate = round(taxable_base * 0.2, 2)

        return {
            'provider': 'country',
            'country': self.country_code(),
            'annual_income': round(annual_income, 2),
            'annual_expenses': round(annual_expenses, 2),
            'dependents': dependents,
            'annual_taxable_base': round(taxable_base, 2),
            'tax_estimate': tax_estimate,
            'options': [{'regime': 'auto', 'tax_estimate': tax_estimate}],
            'recommended_regime': 'auto',
            'recommended_tax': tax_estimate,
        }
