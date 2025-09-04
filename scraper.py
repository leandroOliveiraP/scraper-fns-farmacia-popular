import asyncio
import re
from pathlib import Path
import pandas as pd
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError

# Parâmetros de busca
ANO = 2025
MES = 6                # 1..12
UF = "SANTA CATARINA"  # Full state name as shown in dropdown
TIPO = "Outros Pagamentos"
PROGRAMA = "FARMACIA POPULAR"  # All caps, no accent as shown in dropdown

# Map month number to visible name
MES_MAP = {
    1: "Janeiro",
    2: "Fevereiro", 
    3: "Março",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro"
}

MES_TEXTO = MES_MAP[MES]

OUT_CSV = Path("data") / f"fns_{PROGRAMA.replace(' ', '_').lower()}_{UF}_{ANO:04d}-{MES:02d}.csv"

def normalize(s: str) -> str:
    """Normalize text by removing extra whitespace"""
    return re.sub(r"\s+", " ", s.strip())

async def debug_page_elements(page):
    """Debug function to see what dropdowns are available on the page"""
    print("  🔍 Debugging page elements...")
    
    # Check for all select elements
    select_elements = await page.locator("select").all()
    print(f"  Found {len(select_elements)} select elements:")
    for i, select in enumerate(select_elements):
        name = await select.get_attribute("name") or "no-name"
        id_attr = await select.get_attribute("id") or "no-id"
        print(f"    {i+1}. name='{name}', id='{id_attr}'")
    
    # Check for all comboboxes
    comboboxes = await page.get_by_role("combobox").all()
    print(f"  Found {len(comboboxes)} combobox elements:")
    for i, cb in enumerate(comboboxes):
        name = await cb.get_attribute("name") or "no-name"
        id_attr = await cb.get_attribute("id") or "no-id"
        aria_label = await cb.get_attribute("aria-label") or "no-label"
        print(f"    {i+1}. name='{name}', id='{id_attr}', aria-label='{aria_label}'")

async def debug_dropdown_options(page, selector, dropdown_name):
    """Debug function to see what options are available in a specific dropdown"""
    print(f"  🔍 Debugging {dropdown_name} dropdown options...")
    try:
        dropdown = page.locator(selector)
        await dropdown.wait_for(state="visible", timeout=5000)
        
        # Try to get options from select element
        options = await dropdown.locator("option").all()
        if options:
            print(f"  Found {len(options)} options in {dropdown_name}:")
            for i, option in enumerate(options):
                option_text = (await option.text_content() or "").strip()
                option_value = await option.get_attribute("value") or "no-value"
                print(f"    {i+1}. text='{option_text}', value='{option_value}'")
        else:
            print(f"  No options found in {dropdown_name} select element")
            
        # If it's a combobox, try clicking it to see options
        try:
            await dropdown.click()
            await page.wait_for_timeout(1000)
            
            # Look for option elements that appear after clicking
            visible_options = await page.get_by_role("option").all()
            if visible_options:
                print(f"  Found {len(visible_options)} visible options after clicking:")
                for i, option in enumerate(visible_options):
                    option_text = (await option.text_content() or "").strip()
                    print(f"    {i+1}. text='{option_text}'")
            else:
                print(f"  No visible options found after clicking {dropdown_name}")
        except Exception as e:
            print(f"  Error clicking {dropdown_name}: {e}")
            
    except Exception as e:
        print(f"  Error debugging {dropdown_name}: {e}")

async def select_combobox(page, selector, text, timeout=15000):
    """
    Handle combobox selection by clicking and selecting from visible options
    """
    text = str(text).strip()
    print(f"  Selecting '{text}' from combobox...")
    
    try:
        # Find the combobox element
        combobox = page.locator(selector)
        await combobox.wait_for(state="visible", timeout=timeout)
        await combobox.scroll_into_view_if_needed()
        
        # Click to open the dropdown
        await combobox.click()
        await page.wait_for_timeout(1000)  # Wait for options to appear
        
        # Find and click the matching option
        # Try exact match first
        try:
            option = page.get_by_role("option").filter(has_text=re.compile(f"^{re.escape(text)}$"))
            await option.wait_for(state="visible", timeout=5000)
            await option.click()
            print(f"  ✓ Selected '{text}' from combobox (exact match)")
            return
        except:
            # Try partial match
            try:
                option = page.get_by_role("option").filter(has_text=re.compile(re.escape(text), re.I))
                await option.wait_for(state="visible", timeout=5000)
                await option.click()
                print(f"  ✓ Selected '{text}' from combobox (partial match)")
                return
            except:
                # Try to find any option containing the text
                all_options = await page.get_by_role("option").all()
                for option in all_options:
                    option_text = (await option.text_content() or "").strip()
                    if text.lower() in option_text.lower():
                        await option.click()
                        print(f"  ✓ Selected '{option_text}' from combobox (contains match)")
                        return
                        
    except Exception as e:
        print(f"  ⚠ Error selecting from combobox: {e}")
        raise

async def select_dropdown(page, selector=None, role_name=None, text=None, timeout=15000):
    """
    Robust dropdown selection that handles both <select> elements and combobox patterns
    """
    if text is None:
        raise ValueError("text parameter is required")

    text = str(text).strip()
    print(f"  Selecting '{text}' from dropdown...")

    # Method 1: Try real <select> element first
    if selector:
        try:
            select_element = page.locator(selector)
            await select_element.wait_for(state="visible", timeout=timeout)
            await select_element.scroll_into_view_if_needed()
            
            # Try direct selection by label/value
            try:
                await select_element.select_option(label=text)
                print(f"  ✓ Selected '{text}' using label")
                return
            except:
                # Fallback: manually find matching option
                options = await select_element.locator("option").all()
                for option in options:
                    option_text = (await option.text_content() or "").strip()
                    if option_text == text:
                        option_value = await option.get_attribute("value")
                        if option_value:
                            await select_element.select_option(value=option_value)
                        else:
                            await select_element.select_option(label=text)
                        print(f"  ✓ Selected '{text}' using manual option matching")
                        return
        except PlaywrightTimeoutError:
            print(f"  ⚠ Timeout waiting for select element: {selector}")
            # Try as combobox instead
            try:
                await select_combobox(page, selector, text, timeout)
                return
            except:
                # Debug what's available when this fails
                await debug_page_elements(page)
        except Exception as e:
            print(f"  ⚠ Error with select element: {e}")
            # Try as combobox instead
            try:
                await select_combobox(page, selector, text, timeout)
                return
            except:
                pass

    # Method 2: Try combobox pattern
    if role_name:
        try:
            # Find combobox by accessible name (more flexible than regex)
            comboboxes = page.get_by_role("combobox")
            combobox = None
            
            # Try to find combobox by name attribute or accessible name
            for cb in await comboboxes.all():
                name_attr = await cb.get_attribute("name")
                accessible_name = await cb.get_attribute("aria-label")
                if (name_attr and role_name.lower() in name_attr.lower()) or \
                   (accessible_name and role_name.lower() in accessible_name.lower()):
                    combobox = cb
                    break
            
            if not combobox:
                # Fallback: use the role_name pattern matching
                combobox = page.get_by_role("combobox").filter(has_text=re.compile(role_name, re.I))
            
            await combobox.wait_for(state="visible", timeout=timeout)
            await combobox.scroll_into_view_if_needed()
            await combobox.click()
            
            # Wait a bit for dropdown to populate
            await page.wait_for_timeout(500)
            
            # Find exact matching option
            option = page.get_by_role("option").filter(has_text=re.compile(f"^{re.escape(text)}$"))
            await option.wait_for(state="visible", timeout=5000)
            await option.click()
            
            print(f"  ✓ Selected '{text}' from combobox")
            return
            
        except PlaywrightTimeoutError:
            print(f"  ⚠ Timeout waiting for combobox or option: {role_name}")
            # Debug what's available when this fails
            await debug_page_elements(page)
        except Exception as e:
            print(f"  ⚠ Error with combobox: {e}")

    raise RuntimeError(f"Could not select dropdown option: text='{text}', selector='{selector}', role_name='{role_name}'")

async def wait_for_table_load(page, timeout=60000):
    """Wait for table to load and return when ready"""
    try:
        # Wait for table to appear
        await page.get_by_role("table").wait_for(state="visible", timeout=timeout)
        
        # Wait for at least one data row to appear
        await page.locator("table tbody tr").first.wait_for(state="visible", timeout=10000)
        
        # Small delay to ensure all content is loaded
        await page.wait_for_timeout(1000)
        
        print("  ✓ Table loaded successfully")
        
    except PlaywrightTimeoutError:
        raise RuntimeError("Timeout waiting for table to load")

async def scrape_current_page(page, headers):
    """Scrape data from current page"""
    rows_data = []
    
    # Wait for table body to be present
    tbody = page.locator("table tbody")
    await tbody.wait_for(state="visible", timeout=10000)
    
    trs = tbody.locator("tr")
    row_count = await trs.count()
    
    print(f"  Scraping {row_count} rows from current page...")
    
    for i in range(row_count):
        try:
            tds = await trs.nth(i).locator("td").all_text_contents()
            if not tds:
                continue
                
            row = [normalize(x) for x in tds]
            
            # Pad row if shorter than headers
            if len(row) < len(headers):
                row += [""] * (len(headers) - len(row))
            
            # Trim row if longer than headers
            row = row[:len(headers)]
            rows_data.append(row)
            
        except Exception as e:
            print(f"  ⚠ Error scraping row {i}: {e}")
            continue
    
    return rows_data

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  # Set to True for production
        ctx = await browser.new_context(
            locale="pt-BR", 
            viewport={"width": 1440, "height": 900}
        )
        page = await ctx.new_page()

        try:
            print("🔍 Accessing website...")
            await page.goto("https://consultafns.saude.gov.br/#/detalhada", wait_until="domcontentloaded")
            
            # Wait for page to be fully interactive
            await page.wait_for_timeout(2000)

            print("📝 Filling filters...")
            await select_dropdown(page, selector="select[name='ano']", role_name="ano", text=ANO)
            await page.wait_for_timeout(1000)  # Wait after each selection
            
            await select_dropdown(page, selector="select[name='mes']", role_name="mês", text=MES_TEXTO)
            await page.wait_for_timeout(1000)
            
            await select_dropdown(page, selector="select[name='tipoConsulta']", role_name="tipo", text=TIPO)
            await page.wait_for_timeout(1000)
            
            # The programa dropdown is actually called 'grupo' based on debug output
            print("  Waiting for grupo dropdown to populate...")
            await page.wait_for_timeout(2000)
            await select_dropdown(page, selector="select[name='grupo']", role_name="grupo", text=PROGRAMA)
            await page.wait_for_timeout(1000)
            
            # The UF dropdown is actually called 'estado' based on debug output
            await select_dropdown(page, selector="select[name='estado']", role_name="estado", text=UF)
            await page.wait_for_timeout(1000)
            
            # Check if there's a municipio dropdown that needs to be filled
            print("  Checking for municipio dropdown...")
            try:
                municipio_dropdown = page.locator("select[name='municipio']")
                if await municipio_dropdown.count() > 0:
                    print("  Found municipio dropdown - selecting 'Selecione' to get all municipalities")
                    await select_dropdown(page, selector="select[name='municipio']", role_name="municipio", text="Selecione")
                    await page.wait_for_timeout(1000)
                else:
                    print("  No municipio dropdown found")
            except Exception as e:
                print(f"  Error checking municipio dropdown: {e}")

            print("▶️ Submitting query...")
            submit_btn = page.get_by_role("button").filter(has_text=re.compile("consultar", re.I))
            await submit_btn.click()
            
            # Wait for results to load
            await wait_for_table_load(page)

            # Check for pagination info and total records
            print("🔍 Checking for pagination information...")
            try:
                # Look for pagination info text
                pagination_texts = [
                    "Mostrando",
                    "registros",
                    "página",
                    "de",
                    "total"
                ]
                
                for text in pagination_texts:
                    elements = page.locator(f"text={text}")
                    if await elements.count() > 0:
                        for i in range(await elements.count()):
                            element_text = await elements.nth(i).text_content()
                            if element_text:
                                print(f"  Found pagination text: {element_text.strip()}")
            except Exception as e:
                print(f"  Error checking pagination info: {e}")

            # Capture headers
            print("📊 Capturing table headers...")
            header_cells = page.locator("table thead th")
            headers = []
            
            if await header_cells.count() > 0:
                headers = [normalize(h) for h in await header_cells.all_text_contents()]
            else:
                # Fallback: use first row as headers
                first_row_cells = page.locator("table tbody tr:first-child td")
                if await first_row_cells.count() > 0:
                    first_row = await first_row_cells.all_text_contents()
                    headers = [f"col_{i+1}" for i in range(len(first_row))]
                else:
                    raise RuntimeError("Could not determine table structure")

            print(f"  Found {len(headers)} columns: {headers}")

            # Scrape data
            all_rows_data = []
            page_num = 1

            print(f"📋 Scraping data from page {page_num}...")
            current_page_data = await scrape_current_page(page, headers)
            all_rows_data.extend(current_page_data)
            
            # Save initial data
            if all_rows_data:
                df = pd.DataFrame(all_rows_data, columns=headers)
                OUT_CSV.parent.mkdir(exist_ok=True)
                df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")
                print(f"💾 Initial data saved: {len(all_rows_data)} rows")

            # Handle pagination - this site uses numeric pagination (1, 2, 3, ..., 108)
            total_rows_scraped = len(all_rows_data)
            print(f"📊 Total rows scraped so far: {total_rows_scraped}")
            
            # Start from page 2 since we already scraped page 1
            current_page = 2
            max_pages = 108  # Based on the pagination info we saw
            
            # Try to get the actual pagination function from the page
            try:
                # Check if we can access the pagination function directly
                pagination_available = await page.evaluate("""
                    () => {
                        // Look for pagination functions in the page
                        if (window.angular && window.angular.element) {
                            const body = window.angular.element(document.body);
                            const scope = body.scope();
                            if (scope && scope.$parent) {
                                // Try to find pagination controller
                                const paginationCtrl = scope.$parent;
                                if (paginationCtrl.params && paginationCtrl.params.page) {
                                    return true;
                                }
                            }
                        }
                        return false;
                    }
                """)
                print(f"  Pagination function available: {pagination_available}")
            except Exception as e:
                print(f"  Could not check pagination function: {e}")
            
            while current_page <= max_pages:
                try:
                    print(f"➡️ Moving to page {current_page}...")
                    
                    # First, try to close any modal that might be interfering
                    try:
                        modal_close_btn = page.locator(".modal .close, .modal [aria-label='Close'], .modal .btn-close")
                        if await modal_close_btn.count() > 0:
                            await modal_close_btn.first.click()
                            await page.wait_for_timeout(500)
                            print("  Closed interfering modal")
                    except:
                        pass
                    
                    # Look for the page number in pagination with more specific selectors
                    page_btn = None
                    
                    # More specific selectors for pagination links
                    page_selectors = [
                        f".pagination a[ng-click*='params.page({current_page})']",
                        f".pagination a[ng-click*='page({current_page})']",
                        f"a[ng-click*='params.page({current_page})']",
                        f"a[ng-click*='page({current_page})']",
                        f".pagination a:has-text('{current_page}'):not([ng-click*='count'])",
                        f"a:has-text('{current_page}'):not([ng-click*='count']):not([ng-click*='showReleaseNotes'])"
                    ]
                    
                    for selector in page_selectors:
                        try:
                            btn = page.locator(selector)
                            if await btn.count() > 0:
                                first_btn = btn.first
                                if await first_btn.is_visible():
                                    page_btn = first_btn
                                    print(f"  Found page button with selector: {selector}")
                                    break
                        except:
                            continue
                    
                    if page_btn:
                        try:
                            # Try normal click first
                            await page_btn.click(timeout=5000)
                        except:
                            try:
                                # If normal click fails, try force click
                                await page_btn.click(force=True, timeout=5000)
                                print("  Used force click to bypass modal")
                            except:
                                try:
                                    # If force click fails, try JavaScript click
                                    await page_btn.evaluate("element => element.click()")
                                    print("  Used JavaScript click to bypass modal")
                                except Exception as e:
                                    print(f"  All click methods failed: {e}")
                                    # Try direct JavaScript navigation as last resort
                                    try:
                                        await page.evaluate(f"""
                                            () => {{
                                                // Try to find and call the pagination function directly
                                                if (window.angular && window.angular.element) {{
                                                    const body = window.angular.element(document.body);
                                                    const scope = body.scope();
                                                    if (scope && scope.$parent && scope.$parent.params && scope.$parent.params.page) {{
                                                        scope.$parent.params.page({current_page});
                                                        scope.$parent.$apply();
                                                        return true;
                                                    }}
                                                }}
                                                return false;
                                            }}
                                        """)
                                        print("  Used direct JavaScript pagination")
                                    except Exception as js_e:
                                        print(f"  JavaScript pagination also failed: {js_e}")
                                        current_page += 1
                                        continue
                        
                        await page.wait_for_timeout(3000)  # Wait for page to load
                        
                        print(f"📋 Scraping data from page {current_page}...")
                        
                        # Wait for table to load on new page
                        await wait_for_table_load(page)
                        
                        current_page_data = await scrape_current_page(page, headers)
                        all_rows_data.extend(current_page_data)
                        
                        total_rows_scraped = len(all_rows_data)
                        print(f"📊 Total rows scraped so far: {total_rows_scraped}")
                        
                        # Save data every 10 pages to avoid losing progress
                        if current_page % 10 == 0:
                            df = pd.DataFrame(all_rows_data, columns=headers)
                            df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")
                            print(f"💾 Progress saved: {total_rows_scraped} rows")
                        
                        # Safety check - if no new data was scraped, we might be stuck
                        if len(current_page_data) == 0:
                            print("⚠️ No new data found on this page, stopping pagination")
                            break
                            
                        current_page += 1
                    else:
                        print(f"⚠️ Could not find page {current_page} button, trying next page...")
                        current_page += 1
                        
                        # If we can't find the next few pages, stop
                        if current_page > max_pages:
                            print("📄 Reached end of pagination")
                            break
                        
                except Exception as e:
                    print(f"⚠ Error during pagination on page {current_page}: {e}")
                    current_page += 1
                    
                    # If we have too many errors, stop
                    if current_page > max_pages:
                        print(f"📊 Final total: {len(all_rows_data)} rows scraped")
                        break

            if not all_rows_data:
                raise RuntimeError("No data was scraped from the website")

            # Create DataFrame and save final data
            print("💾 Saving final data to CSV...")
            df = pd.DataFrame(all_rows_data, columns=headers)
            OUT_CSV.parent.mkdir(exist_ok=True)
            df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")

            print(f"✅ Scraping completed successfully!")
            print(f"📁 File saved to: {OUT_CSV.resolve()}")
            print(f"📊 Total records scraped: {len(df)} rows")
            print(f"📄 Total pages processed: {current_page - 1}")
            print(f"📋 Columns: {', '.join(headers)}")

        except Exception as e:
            print(f"❌ Error during scraping: {e}")
            raise
        finally:
            await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
