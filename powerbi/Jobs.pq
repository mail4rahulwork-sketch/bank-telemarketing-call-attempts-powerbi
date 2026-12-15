let
    Source = Csv.Document(Web.Contents("https://raw.githubusercontent.com/mail4rahulwork-sketch/bank-telemarketing-call-attempts-powerbi/main/data/jobs.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Headers, {{"job", type text}, {"prev", type text}, {"age_band", type text}, {"clients", Int64.Type}, {"subs", Int64.Type}})
in
    Typed
