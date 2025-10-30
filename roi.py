import investpy
from datetime import date


def get_hist_data(etf, from_date, to_date):
    all_etf_df = investpy.get_etfs()
    #eur_etf_df = all_etf_df[all_etf_df.currency == 'EUR']
    vwce_etf = all_etf_df[all_etf_df['symbol'].str.contains('vwce', case=False)].iloc[0]
    vwce_hist_df = investpy.get_etf_historical_data(etf=vwce_etf.get('name'), country=vwce_etf.get('country'),
                                                    from_date='01/01/2010', to_date=date.today().strftime('%d/%m/%Y'))

    return vwce_hist_df


def calculate_roi(hist_df, buying_day, invest_amount, sell_date):
    buy_days_df = hist_df[hist_df.index.map(lambda x: x.day) == buying_day]
    print(len(buy_days_df.index))
    total_shares = sum(invest_amount / buy_days_df.Open)
    sell_value = hist_df.loc[sell_date, 'Open']
    current_total = total_shares * sell_value
    roi = current_total - invest_amount * len(buy_days_df.index)

    return roi


def calculate_sd_by_day(vwce_hist_df, sell_date):
    for day in range(1, 30):
        roi = calculate_roi(hist_df=vwce_hist_df,
                            buying_day=day,
                            invest_amount=400,
                            sell_date='26/11/2021')
        print(roi)


# calculate_sd_by_day(get_hist_data())