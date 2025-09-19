# Introduction To Aider

In this project, you are expected to use aider to assist your coding. I will offer some basic skills that bootstrap your work.

Before starting follwing steps, please read canvas [announcement](https://canvas.wisc.edu/courses/478879/discussion_topics/2237793) to 1) redeem your GCP coupon 2) create a billing account that uses the coupon. 3) create a GCP Project for your cs544 course usage. While this tutorial won't guide you through these steps, we offer a pre-check list.

## <a id="precheck"> GCP Pre-check </a>

In this section, we will check if you have created a GCP project that is linked to the billing account with the coupon.

Go to https://console.cloud.google.com/billing, ![1757963040416](img/1757963040416.png), click "Your projects" and find out the GCP project you created for cs544 course. 

Click the button under "Billing account" column, the page will navigate to the billing account page, looks like this:
![1757963186844](img/1757963186844.png)
Find and click the "credit" section at the page's left side bar, you will see a credit named "Intro to Big Data Systems (CS 544) sep25" as well as how many credits you have.
![1757963267217](img/1757963267217.png)

Now you are ready to start following steps.

## Installation & Configuration

In this section, we will 1) install aider, 2) get the Google Gemini API key at usage tier 1, 3) connect the aider to Gemini, then eventually 4) set a $30 Gemini budget limit.

1. Install aider with following commands, other ways of installation are also acceptable.

````shell
python -m pip install aider-install
aider-install
````

2. Navigate to https://aistudio.google.com/apikey, login to Google with your school account if prompted. Click "Create API key" button at the top-right corner, a small window will pop-up,
Search for the GCP project you created for cs544 course, then click "Create API key in existing project" button.
![image-20250911152351231](img/image-20250911152351231.png)


   Then you will see your Gemini API key at the end of the same page:
   ![1757964080677](img/1757964080677.png)

   To copy the API key, click on the blue link under "API key" column and a copy button should show up. The Plan column should be "Tier 1". If not, you should 1) Follow the [Pre-check](#precheck) section to check again. 2) wait for 10 minutes and refresh the page.

3. Now we have the Gemini API key, run the following command:

   ```shell
   export GEMINI_API_KEY=<key> # works in Mac/Linux
   ```

   You have to do this every time creating a new terminal, while there is a way to do it only once and it is left for you to explore.

   Next, start the aider with **gemini/gemini-2.5-flash** (and you are **required to gemini/gemini-2.5-flash** for this project) with following commands, don't forget the `--no-gitignore` flag!

   ```shell
   # Change directory into your repo
   cd /to/your/project
   
   # You can run the Gemini 2.5 flash for free with limit usage
   aider --model gemini/gemini-2.5-flash --no-gitignore --auto-commit
   ```

​	Now ask aider a simple question to check if it works:

```shell
> /ask what is my projects?     

Your project appears to be a distributed data processing and storage system focused on weather station data.
```

>You might be prompted with `Add file to the chat? (Y)es/(N)o/(A)ll/(S)kip all/(D)on't ask again [Yes]: `, [only answer yes when a file needs to be edited](https://aider.chat/docs/usage/tips.html#dont-add-lots-of-files-to-the-chat).

## Work With Aider

In the previous section, we start the aider in our terminal. 

If you want to ask Aider a question without changing any files, write a prompt starting with `/ask`:

```sh
> /ask where should I start this project？
```

If you want aider to debug and modify your files:

```sh
> I think the `ConsistencyLevel` at server line 29 is wrong, help me fix it.              
You are correct; the ConsistencyLevel.QUORUM for max_statement is likely incorrect based on the README.md's requirement that "R + W > RF" to avoid inconsistent results, where RF is 3 and W is 1.

(aider then fixes your code and run git commit automatically)
```

If you need to type multiple-line message, start it with `{` and end with `}`.

```
{python
def hello():
    print("Hello}")
python}
```

You can also start aider in [browser mode](https://aider.chat/docs/usage/browser.html), just like talking to Gemini in a webpage which knows all about your project. This is also left for you to explore.

## Common Questions

1. how to check my API usage: We are at the tier 1, this means you have very generous free usage quota and will be charged when free quota are used out. See your how you will be charged at https://ai.google.dev/gemini-api/docs/rate-limits#tier-1. If you would like to see how many tokens or requests you have used, go to https://aistudio.google.com/usage. [Precheck  section](#precheck) offers a way to check how many credits you have left, be aware that the credits left could have a delay of 24 hours.
2. Always say no when prompted:

   ```shell
   Add .aider* to .gitignore (recommended)? (Y)es/(N)o [Yes]: n       
   ```

   If you have ever typed yes, navigate to the `.gitignore` file under the project directory, remove the line that is exact `.aider*`

3. What should I do when asked `Add file to the chat`? [only answer yes when a file needs to be edited](https://aider.chat/docs/usage/tips.html#dont-add-lots-of-files-to-the-chat).

4. How to uninstall aider? Run `pip3 uninstall aider-install` and `uv tool uninstall aider-chat`.
