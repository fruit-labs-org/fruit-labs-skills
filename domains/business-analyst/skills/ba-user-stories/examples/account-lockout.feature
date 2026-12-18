# Trace: FR-021, FR-022, NFR-007
@security @auth
Feature: Account lockout after repeated failed sign-in
  As a security officer
  I want accounts locked after repeated failed sign-ins
  So that password-guessing attacks are stopped without blocking real customers for long

  Background:
    Given a customer account "test-customer-01" exists with status "active"

  Rule: An account locks after 5 failed attempts within 15 minutes

    Scenario Outline: Failed attempts below and at the limit
      Given the customer has made <previous> failed sign-in attempts in the last 15 minutes
      When the customer signs in with a wrong password
      Then the account status is "<status>"
      And the customer sees the message "<message>"

      Examples:
        | previous | status | message                                         |
        | 3        | active | Email or password is incorrect.                 |
        | 4        | locked | Your account is locked. Try again in 30 minutes. |

    Scenario: Failed attempts outside the 15-minute window do not count
      Given the customer made 4 failed sign-in attempts 16 minutes ago
      When the customer signs in with a wrong password
      Then the account status is "active"

  Rule: A locked account unlocks after 30 minutes or by an administrator

    Background:
      Given the account was locked at 10:00

    Scenario: Automatic unlock after 30 minutes
      When the customer signs in with the correct password at 10:30
      Then the customer is signed in

    Scenario: Still locked before 30 minutes
      When the customer signs in with the correct password at 10:29
      Then the customer sees the message "Your account is locked. Try again in 30 minutes."

    Scenario: Administrator unlocks the account
      When an administrator unlocks the account with the reason "verified by phone"
      Then the account status is "active"
      And the audit log records the administrator, the time and the reason
