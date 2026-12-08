# A release that starts but never becomes healthy, for testing rollback.
FROM mustang-events:good
CMD ["sleep", "infinity"]
