from behave import then
from apps.tenant.utils.tenant_context_util import getCurrentTenant


@then("the current tenant should be '{expected_tenant}'")
def step_check_tenant(context, expected_tenant):
    actual = getCurrentTenant()
    assert (
        actual == expected_tenant
    ), f"Expected tenant '{expected_tenant}', got '{actual}'"
