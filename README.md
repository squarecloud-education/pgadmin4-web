<p align="center">
  <a href="https://squarecloud.app/en/templates/pgadmin4-web"><img alt="pgAdmin 4 on Square Cloud: Your PostgreSQL in any browser" src="https://cdn.squarecloud.app/png/github/cover/pgadmin.png" width="100%"></a>
</p>

# Host pgAdmin 4 on Square Cloud

Run [pgAdmin 4](https://www.pgadmin.org/) on the web and manage your PostgreSQL databases from any browser, at an HTTPS address of yours. Install it from the dashboard with a generated password, or upload the ready-made zip from this repository. No coding needed.

**[Install pgAdmin 4](https://squarecloud.app/en/templates/pgadmin4-web)** · [Download project.zip](https://github.com/squarecloud-education/pgadmin4-web/releases/latest) · [Full guide](https://docs.squarecloud.app/en/tutorials/how-to-deploy-pgadmin)

<table>
<tr>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/grid-dark.png"><img alt="A table with its rows" src="https://cdn.squarecloud.app/png/github/tile/grid-light.png" width="100%"></picture><br><b>See your data</b><br>Browse tables and edit rows.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/terminal-dark.png"><img alt="A terminal with a query" src="https://cdn.squarecloud.app/png/github/tile/terminal-light.png" width="100%"></picture><br><b>Run SQL</b><br>A query editor with history.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/domains-dark.png"><img alt="An address bar with a padlock" src="https://cdn.squarecloud.app/png/github/tile/domains-light.png" width="100%"></picture><br><b>From anywhere</b><br>HTTPS at a subdomain of yours, with login.</td>
</tr>
</table>

| What you need | |
| --- | --- |
| Memory | 1 GB of RAM |
| Plan | [Hobby](https://squarecloud.app/en/pricing) or higher. To also host the PostgreSQL on Square Cloud, Standard or higher |
| Versions | pgAdmin `9.19` and Gunicorn `27.0.1`, pinned in `requirements.txt` |

## Install from the dashboard

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/dashboard-dark.png"><img alt="Pick the template, fill in the form and open your application" src="https://cdn.squarecloud.app/png/github/band/dashboard-light.png" width="100%"></picture></p>

1. Sign up on the [Square Cloud signup page](https://squarecloud.app/en/signup) and choose a [plan](https://squarecloud.app/en/pricing).
2. Open the [pgAdmin template](https://squarecloud.app/en/templates/pgadmin4-web), choose the name and the subdomain, and type the email you will log in with.
3. Install it. The dashboard generates the password and shows it once, at the end of the installation: save it. Then [log in](#log-in-and-add-your-postgresql).

## Upload the project yourself

### 1. Create your account and choose a plan

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/account-dark.png"><img alt="Your account, the plan and the payment" src="https://cdn.squarecloud.app/png/github/band/account-light.png" width="100%"></picture></p>

Sign up on the [Square Cloud signup page](https://squarecloud.app/en/signup) with your email. Hosting on Square Cloud requires an active plan, and the upload asks for one. pgAdmin needs **1 GB of RAM**: the **Hobby plan** runs it. To also host the PostgreSQL database on Square Cloud, choose the **Standard plan** or higher, where databases start. The [pricing page](https://squarecloud.app/en/pricing) compares every plan.

### 2. Download the project

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/download-dark.png"><img alt="From the repository to a ready-made zip" src="https://cdn.squarecloud.app/png/github/band/download-light.png" width="100%"></picture></p>

Download **`project.zip`** from the [latest release](https://github.com/squarecloud-education/pgadmin4-web/releases/latest). You don't need to extract it.

### 3. Upload it to Square Cloud

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/upload-dark.png"><img alt="The zip goes up and the application is online" src="https://cdn.squarecloud.app/png/github/band/upload-light.png" width="100%"></picture></p>

1. Open the [new application page](https://squarecloud.app/en/dashboard/new) and drop the `project.zip` there.
2. Check that **Publish with a subdomain** is on and choose a subdomain, for example `my-pgadmin`: your pgAdmin will be at `https://my-pgadmin.squareweb.app`.
3. Under **Environment variables**, fill in these two, which come empty. pgAdmin uses them to create your login on the first start.

   | Variable | Value |
   | --- | --- |
   | `PGADMIN_SETUP_EMAIL` | The email you will log in with |
   | `PGADMIN_SETUP_PASSWORD` | A strong password, only yours, for example the output of `openssl rand -base64 24` |

4. Click **Deploy**.

pgAdmin does not start while either variable is empty. It only reads them when it creates its database, on the first start: to change your email or password later, use pgAdmin's own settings.

## Log in and add your PostgreSQL

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/login-dark.png"><img alt="Your address, your password and your tables" src="https://cdn.squarecloud.app/png/github/band/login-light.png" width="100%"></picture></p>

Open `https://my-pgadmin.squareweb.app`, with your subdomain, and log in with the email and password you set. Then right-click **Servers**, choose **Register > Server** and fill in the connection of your PostgreSQL.

- No database yet? See [how to create a database](https://docs.squarecloud.app/en/tutorials/how-to-deploy-your-database) on Square Cloud.
- A Square Cloud PostgreSQL also needs its certificate in pgAdmin: the [full guide](https://docs.squarecloud.app/en/tutorials/how-to-deploy-pgadmin#first-access) shows each field.
- Only want to look at tables and edit rows of a Square Cloud database? The [Database Explorer](https://docs.squarecloud.app/en/services/databases/explorer) is already in the dashboard.

## What's inside

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/inside-dark.png"><img alt="The project's files, its settings and its start command" src="https://cdn.squarecloud.app/png/github/band/inside-light.png" width="100%"></picture></p>

- `requirements.txt`: **pgAdmin 9.19**, served by **Gunicorn 27.0.1**, both pinned.
- `main.py`: starts pgAdmin on port 80 with a single worker (more workers cause CSRF errors).
- `config_local.py`: runs pgAdmin in server mode, limits failed logins and keeps its data in the `.pgadmin4` folder of your application.
- `squarecloud.app`: the [Square Cloud configuration file](https://docs.squarecloud.app/en/getting-started/config-file).

## Help and contributing

- Questions about hosting: [Square Cloud support](https://squarecloud.app/en/support) or the [Discord community](https://discord.gg/squarecloudofc).
- A problem in this project: open an issue or a pull request in this repository.
- A security problem: report it in private, as the [vulnerability disclosure policy](https://squarecloud.app/en/legal/disclosure) explains.

More projects ready to host: [Square Cloud Education](https://github.com/squarecloud-education).

## Credits

pgAdmin is made by [the pgAdmin Development Team](https://github.com/pgadmin-org/pgadmin4) under the [PostgreSQL License](https://www.pgadmin.org/licence/). The Square Cloud version is maintained by [@josejooj](https://github.com/josejooj).

<p align="center">
  <a href="https://squarecloud.app/en/signup"><img alt="Square Cloud: all-in-one cloud hosting. Applications, databases, storage, network and AI in one place" src="https://cdn.squarecloud.app/png/github/cover/footer-en.png" width="100%"></a>
</p>
