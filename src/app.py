# from bs4 import BeautifulSoup
# import requests
# url = "https://maktabkhooneh.org/learn/machine-learning/"
# response = requests.get(url)


# soup = BeautifulSoup(response.content, "html.parser")



# # #print(soup)
# # items = soup.find_all('section', attrs= {'class': 'cooperates flex flex-col w-full'})
# # #print(len(items))
# # #print(items[0])


# # uni_items = items[0].find_all('span', attrs = {'class': "w-full whitespace-nowrap overflow-hidden text-ellipsis text-lg md:text-base lg:text-lg font-semibold"})
# # print(len(uni_items))
# # for title in uni_items:
# #     print(title.get_txt())


# #  uni_list = soup.select('section.cooperates.flex span.w-full')
# #  print(len(uni_list))
# #  for title in uni_list:
# #      print(title.get_text())


# print('*'*30)

# topic_list = soup.select('div.grid.grid a border-solid.border-black-100')
# print(len(topic_list))
# for topic in topic_list:
#     print(topic.get_text())



import streamlit as st
import scraper


st.title("🛒 TechnoLife Mini Store (Web Scraping)")

st.write("Fetching products from technolife...")

products = scraper.get_products()

if len(products) == 0:
    st.error("No products found! (site structure may have changed)")
else:

    for p in products:

        st.divider()

        st.subheader(p["title"])

        col1, col2 = st.columns(2)

        with col1:
            if p["image"]:
                st.image(p["image"], width=200)

        with col2:
            st.write("💰 Price:", p["price"])
            st.write("⭐ Rating:", p["stars"])
            st.write("🔗 Link:", p["link"])

            st.link_button("View Product", p["link"])