use crawlora_crunchyroll::{Client, CrunchyrollSearchParams, ModelCrunchyrollSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .crunchyroll
        .search(CrunchyrollSearchParams {
            q: Some("One Piece".to_owned()),
            n: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelCrunchyrollSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
