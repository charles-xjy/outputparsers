# from openai import OpenAI

# client = OpenAI(
#     api_key="sk-ZMyKq9qRdcCRKDDWbf8ihY1ELMDne0iVIy44HXbDLnZI7nNI",
#     base_url="https://api.chatanywhere.tech/v1",
# )

# chat_completion = client.chat.completions.create(
#     model="gpt-3.5-turbo",  # 已修正模型名称
#     messages=[
#         {"role": "user", "content": "Tell me something about large language models."}
#     ],
#     stream=True,
# )


# for chunk in chat_completion:
#     # 先判断 choices 列表是否有内容，再访问索引 0
#     if chunk.choices:
#         print(chunk.choices[0].delta.content or "", end="")
score = [10,3,8,9,4]
ans, d = [None] * len(score), dict()
for i, num in enumerate(score):
    d[num] = i
score.sort(reverse=True)
print(d[1])
# for i, num in enumerate(score, 1):
#     if i <= 3:
#         ans[d[num]] = ["", "Gold Medal","Silver Medal","Bronze Medal"][i]
#     else:
#         ans[d[num]] = str(i)
# print(ans)
