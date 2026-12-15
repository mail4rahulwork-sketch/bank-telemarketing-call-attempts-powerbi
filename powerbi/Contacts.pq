let
    Source = Csv.Document(Web.Contents("https://raw.githubusercontent.com/mail4rahulwork-sketch/bank-telemarketing-call-attempts-powerbi/main/data/contacts.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Headers, {{"month", type text}, {"attempts", type text}, {"prev", type text}, {"age_band", type text}, {"contact", type text}, {"clients", Int64.Type}, {"subs", Int64.Type}, {"calls", Int64.Type}}),
    MonthNo = Table.AddColumn(Typed, "month_no", each List.PositionOf({"mar","apr","may","jun","jul","aug","sep","oct","nov","dec"}, [month]) + 3, Int64.Type),
    PrevLabel = Table.AddColumn(MonthNo, "previous_campaign", each if [prev] = "yes_before" then "Said yes before" else if [prev] = "no_before" then "Said no before" else "New to campaigns", type text)
in
    PrevLabel
