Feature: Tenant context verification

 Scenario Outline: Verify current tenant is correctly set
  Then the current tenant should be <expected_tenant>

  Examples:
    | expected_tenant |
    | tenant          |