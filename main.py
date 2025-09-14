import streamlit as st
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import pandas as pd
import time
import re
import json
import io
import os
import shutil
from pathlib import Path

class YouTubeChannelScraper:
    def __init__(self):
        self.setup_driver()
    
    def setup_driver(self):
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        
        driver_created = False
        
        # Method 1: Try local chromedriver.exe first
        if os.path.exists("chromedriver.exe"):
            try:
                service = Service(os.path.abspath("chromedriver.exe"))
                self.driver = webdriver.Chrome(service=service, options=chrome_options)
                driver_created = True
                st.success("Using local ChromeDriver")
            except Exception:
                pass
        
        # Method 2: Try webdriver-manager
        if not driver_created:
            try:
                from webdriver_manager.chrome import ChromeDriverManager
                
                # Clear cache
                cache_path = Path.home() / ".wdm"
                if cache_path.exists():
                    try:
                        shutil.rmtree(cache_path)
                    except:
                        pass
                
                driver_path = ChromeDriverManager().install()
                if os.path.exists(driver_path) and os.path.getsize(driver_path) > 1000:
                    service = Service(driver_path)
                    self.driver = webdriver.Chrome(service=service, options=chrome_options)
                    driver_created = True
                    st.success("ChromeDriver downloaded and initialized")
            except Exception:
                pass
        
        # Method 3: Try system PATH
        if not driver_created:
            try:
                self.driver = webdriver.Chrome(options=chrome_options)
                driver_created = True
                st.success("Using system ChromeDriver")
            except Exception:
                pass
        
        # Method 4: Download ChromeDriver manually
        if not driver_created:
            try:
                import urllib.request
                import zipfile
                import subprocess
                
                st.info("Downloading ChromeDriver...")
                
                # Get Chrome version
                chrome_version = "120"  # Default
                try:
                    version_output = subprocess.check_output([
                        'reg', 'query', 'HKEY_CURRENT_USER\\Software\\Google\\Chrome\\BLBeacon', 
                        '/v', 'version'
                    ], shell=True, text=True)
                    for line in version_output.split('\n'):
                        if 'version' in line.lower():
                            full_version = line.split()[-1]
                            chrome_version = full_version.split('.')[0]
                            break
                except:
                    pass
                
                # Download ChromeDriver
                try:
                    # For newer versions (115+)
                    api_url = f"https://googlechromelabs.github.io/chrome-for-testing/LATEST_RELEASE_{chrome_version}"
                    response = urllib.request.urlopen(api_url)
                    latest_version = response.read().decode('utf-8').strip()
                    download_url = f"https://edgedl.me.gvt1.com/edgedl/chrome/chrome-for-testing/{latest_version}/win64/chromedriver-win64.zip"
                except:
                    # Fallback to older API
                    api_url = f"https://chromedriver.storage.googleapis.com/LATEST_RELEASE_{chrome_version}"
                    response = urllib.request.urlopen(api_url)
                    latest_version = response.read().decode('utf-8').strip()
                    download_url = f"https://chromedriver.storage.googleapis.com/{latest_version}/chromedriver_win32.zip"
                
                # Download and extract
                urllib.request.urlretrieve(download_url, "chromedriver.zip")
                with zipfile.ZipFile("chromedriver.zip", 'r') as zip_ref:
                    zip_ref.extractall(".")
                os.remove("chromedriver.zip")
                
                # Find the chromedriver.exe
                driver_exe = None
                for root, dirs, files in os.walk("."):
                    for file in files:
                        if file == "chromedriver.exe":
                            driver_exe = os.path.join(root, file)
                            break
                    if driver_exe:
                        break
                
                if driver_exe:
                    # Move to current directory
                    if driver_exe != "./chromedriver.exe":
                        shutil.move(driver_exe, "./chromedriver.exe")
                    
                    service = Service(os.path.abspath("chromedriver.exe"))
                    self.driver = webdriver.Chrome(service=service, options=chrome_options)
                    driver_created = True
                    st.success("ChromeDriver downloaded and initialized")
            except Exception as e:
                st.error(f"Download failed: {e}")
        
        if not driver_created:
            st.error("Could not initialize ChromeDriver")
            st.markdown("**Manual Setup Required:**")
            st.markdown("1. Go to https://chromedriver.chromium.org/downloads")
            st.markdown("2. Download ChromeDriver matching your Chrome version")
            st.markdown("3. Extract chromedriver.exe to your project folder")
            st.markdown("4. Restart the app")
            raise Exception("ChromeDriver initialization failed")
    
    def extract_channel_info(self, channel_url):
        st.write(f"Scraping channel: {channel_url}")
        self.driver.get(channel_url.rstrip('/') + '/about')
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        time.sleep(3)

        page_source = self.driver.page_source
        soup = BeautifulSoup(page_source, "html.parser")
        channel_info = {
            'channel_url': channel_url,
            'channel_name': '',
            'description': '',
            'subscriber_count': '',
            'video_count': '',
            'view_count': '',
            'join_date': '',
            'country': '',
            'email': '',
            'links': [],
            'social_media': {},
            'custom_links': []
        }

        # Channel Name
        try:
            channel_info["channel_name"] = soup.title.text.replace("- YouTube", "").strip()
        except:
            pass

        # Description
        try:
            desc_tag = soup.find("yt-attributed-string", {"id": "description-container"})
            if desc_tag:
                desc_span = desc_tag.find("span", class_="yt-core-attributed-string")
                channel_info["description"] = desc_span.get_text("\n").strip() if desc_span else desc_tag.get_text("\n").strip()
        except Exception as e:
            print("Description not found:", e)

        # Stats
        try:
            info_table = soup.find("div", id="additional-info-container")
            if info_table:
                for tr in info_table.find_all("tr", class_="description-item"):
                    tds = tr.find_all("td")
                    if not tds or len(tds) < 2: continue
                    label = tds[0].get_text().strip().lower()
                    value = tds[1].get_text().strip()

                    if "subscriber" in value.lower():
                        channel_info["subscriber_count"] = value
                    elif "video" in value.lower():
                        channel_info["video_count"] = value
                    elif "view" in value.lower():
                        channel_info["view_count"] = value
                    elif "join" in value.lower():
                        channel_info["join_date"] = value
                    elif "united" in value.lower() or "india" in value.lower() or "kingdom" in value.lower() or "country" in label:
                        channel_info["country"] = value
                    elif "youtube.com/" in value:
                        channel_info["channel_url"] = value
        except Exception as e:
            print("Stats parse error:", e)

        # Links
        try:
            link_container = soup.find("div", id="link-list-container")
            if link_container:
                for link_vm in link_container.find_all("yt-channel-external-link-view-model"):
                    link_title = ""
                    link_title_span = link_vm.find("span", class_="ytChannelExternalLinkViewModelTitle")
                    if link_title_span:
                        link_title = link_title_span.get_text(strip=True)
                    
                    a_tag = link_vm.find("a", href=True)
                    if a_tag:
                        url = a_tag['href']
                        q_match = re.search(r"q=(https?%3A%2F%2F[^\&]+)", url)
                        if q_match:
                            url = requests.utils.unquote(q_match.group(1))
                        else:
                            url = a_tag['href']
                        text = a_tag.get_text(strip=True)
                        channel_info["links"].append({"text": text, "url": url})

                        url_lc = url.lower()
                        if "instagram.com" in url_lc:
                            channel_info["social_media"]["instagram"] = url
                        elif "twitter.com" in url_lc or "x.com" in url_lc:
                            channel_info["social_media"]["twitter"] = url
                        elif "facebook.com" in url_lc:
                            channel_info["social_media"]["facebook"] = url
                        elif "tiktok.com" in url_lc:
                            channel_info["social_media"]["tiktok"] = url
                        elif "linktr.ee" in url_lc or "linktree" in url_lc:
                            channel_info["social_media"]["linktree"] = url
                        else:
                            channel_info["custom_links"].append({"text": text, "url": url})
        except Exception as e:
            print("Links parse error:", e)

        # Email
        try:
            mailto = soup.find("a", href=re.compile(r"mailto:"))
            if mailto:
                channel_info["email"] = mailto['href'].replace("mailto:", "")
            else:
                desc_text = channel_info["description"]
                email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
                found = re.findall(email_pattern, desc_text)
                if found:
                    channel_info["email"] = found[0]
        except Exception as e:
            print("Email parse error:", e)

        return channel_info

    def create_dataframe(self, channel_info):
        data = {
            'Channel Name': [channel_info['channel_name']],
            'Channel URL': [channel_info['channel_url']],
            'Description': [channel_info['description']],
            'Subscriber Count': [channel_info['subscriber_count']],
            'Video Count': [channel_info['video_count']],
            'View Count': [channel_info['view_count']],
            'Join Date': [channel_info['join_date']],
            'Country': [channel_info['country']],
            'Email': [channel_info['email']],
            'Instagram': [channel_info['social_media'].get('instagram', '')],
            'Twitter/X': [channel_info['social_media'].get('twitter', '')],
            'Facebook': [channel_info['social_media'].get('facebook', '')],
            'TikTok': [channel_info['social_media'].get('tiktok', '')],
            'Linktree': [channel_info['social_media'].get('linktree', '')],
            'All Links': ['; '.join([f"{link['text']}: {link['url']}" for link in channel_info['links']])],
            'Custom Links': ['; '.join([f"{link['text']}: {link['url']}" for link in channel_info['custom_links']])]
        }
        return pd.DataFrame(data)

    def close_driver(self):
        if hasattr(self, 'driver'):
            self.driver.quit()

def main():
    st.set_page_config(page_title="YouTube Channel Scraper", layout="wide")
    
    st.title("YouTube Channel Information Scraper")
    st.markdown("---")
    
    channel_url = st.text_input(
        "Enter YouTube channel URL:",
        placeholder="https://www.youtube.com/@MrBeast"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        output_format = st.selectbox("Choose output format:", ["excel", "csv"], index=0)
    
    if st.button("Start Scraping", type="primary"):
        if not channel_url:
            st.error("Please enter a YouTube channel URL")
            return
        
        if not channel_url.startswith(('http://', 'https://')):
            channel_url = 'https://' + channel_url
        
        if 'youtube.com' not in channel_url:
            st.error("Please provide a valid YouTube channel URL")
            return
        
        scraper = None
        try:
            with st.spinner("Initializing scraper..."):
                scraper = YouTubeChannelScraper()
            
            with st.spinner("Scraping channel information..."):
                channel_info = scraper.extract_channel_info(channel_url)
            
            if channel_info:
                st.success("Channel information retrieved successfully!")
                
                # Display metrics
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Channel Name", channel_info['channel_name'] or "Not found")
                with col2:
                    st.metric("Subscribers", channel_info['subscriber_count'] or "Not found")
                with col3:
                    st.metric("Videos", channel_info['video_count'] or "Not found")
                
                col4, col5, col6 = st.columns(3)
                with col4:
                    st.metric("Views", channel_info['view_count'] or "Not found")
                with col5:
                    st.metric("Join Date", channel_info['join_date'] or "Not found")
                with col6:
                    st.metric("Email", channel_info['email'] or "Not found")
                
                # Social media
                if channel_info['social_media']:
                    st.subheader("Social Media Links")
                    for platform, url in channel_info['social_media'].items():
                        st.write(f"**{platform.title()}:** {url}")
                
                # All links
                if len(channel_info['links']) > 0:
                    st.subheader(f"Total Links Found: {len(channel_info['links'])}")
                    for link in channel_info['links']:
                        st.write(f"- {link['text']}: {link['url']}")
                
                # Create dataframe
                df = scraper.create_dataframe(channel_info)
                
                # Download buttons
                if output_format == 'excel':
                    buffer = io.BytesIO()
                    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                        df.to_excel(writer, index=False)
                    buffer.seek(0)
                    
                    st.download_button(
                        label="Download Excel File",
                        data=buffer,
                        file_name=f"{channel_info['channel_name']}_info.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
                else:
                    csv_buffer = io.StringIO()
                    df.to_csv(csv_buffer, index=False)
                    csv_data = csv_buffer.getvalue()
                    
                    st.download_button(
                        label="Download CSV File",
                        data=csv_data,
                        file_name=f"{channel_info['channel_name']}_info.csv",
                        mime="text/csv"
                    )
                
                # Show data table
                st.subheader("Complete Data")
                st.dataframe(df, use_container_width=True)
                
            else:
                st.error("Failed to retrieve channel information.")
        
        except Exception as e:
            st.error(f"An error occurred: {e}")
        
        finally:
            if scraper:
                scraper.close_driver()

if __name__ == "__main__":
    main()