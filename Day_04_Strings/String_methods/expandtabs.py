# expandtabs(): Replaces tab character with spaces, default tab size is 8. It takes tab size argument
challenge = 'I\tam\tlearning\tpython'
print(challenge.expandtabs())   # I       am      learning        python
print(challenge.expandtabs(10))  # I         am        learning  python