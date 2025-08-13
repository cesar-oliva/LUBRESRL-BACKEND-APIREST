from behave import then
from apps.tenant.utils.tenant_context_util import getCurrentTenant


@then("the current tenant should be {expected_tenant}")
def step_check_tenant(context, expected_tenant):
    expected_tenant = expected_tenant.strip().strip("'\"")
    actual = str(getCurrentTenant()).strip()
    print(
        f"🔍 Expected: '{expected_tenant}', Actual from getCurrentTenant(): '{actual}'"
    )
    assert (
        actual == expected_tenant
    ), f"❌ Expected '{expected_tenant}', got '{actual}'"
