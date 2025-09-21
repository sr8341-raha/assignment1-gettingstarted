# ### welcome_assignment_answers
# ### Input - All nine questions given in the assignment.
# ### Output - The right answer for the specific question.

def welcome_assignment_answers(question):
    # Students do not have to follow the skeleton for this assignment.
    # Another way to implement is using a "case" statements similar to C.

    if question == "In Slack, what is the secret passphrase posted in the #lab-python-getting-started channel posted by a TA?":
       # Replace the placeholder below with the EXACT passphrase from Slack (match case/spaces)
        answer = "pcap"

    elif question == "Are encoding and encryption the same? - Yes/No":
        answer = "No"  # string

    elif question == "Is it possible to decrypt a message without a key? - Yes/No":
        answer = "No"  # string

    elif question == "Is it possible to decode a message without a key? - Yes/No":
        answer = "Yes"  # string

    elif question == "Is a hashed message supposed to be un-hashed? - Yes/No":
        answer = "No"  # string

    elif question == "What is the SHA256 hashing value of your NYU email and use the answer in your code - ":
        # SHA256 of "sr8341@nyu.edu" (computed with: echo -n "sr8341@nyu.edu" | shasum -a 256)
        answer = "01c6894cd7a67efeeb4fef378d6fd9f210803189b3cb5b744bec0e933a021efc"  # string

    elif question == "Is MD5 a secured hashing algorithm? - Yes/No":
        answer = "No"  # string

    elif question == "What layer of the TCP/IP model does the protocol DNS belong to? - The answer should be an integer number":
        answer = 5  # int (Application layer in the 5-layer TCP/IP model)

    elif question == "What layer of the TCP/IP model does the protocol ICMP belong to? - The answer should be an integer number":
        answer = 3  # int (Internet/Network layer)

    else:
        # Helpful guard (catches typos/mismatched question text)
        answer = "Invalid question: check spelling/case/punctuation."

    return answer


if __name__ == "__main__":
    # use this space to debug and verify that the program works
    debug_question = "Are encoding and encryption the same? - Yes/No"
    print(welcome_assignment_answers(debug_question))
