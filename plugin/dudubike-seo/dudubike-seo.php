<?php
/**
 * Plugin Name: Du Du Bike SEO
 * Description: Ngon ngu trang (lang, hreflang), chuyen huong 301, bo khoi giao dien khoi sitemap. Tat plugin la tro ve nhu cu.
 * Version: 1.0.0
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

function dudubike_seo_homes() {
	return array(
		'en'      => array( 'electric-motorbike-rental-da-nang', '/' ),
		'vi'      => array( 'vi', '/vi/' ),
		'ko'      => array( 'ko', '/ko/' ),
		'zh-Hans' => array( 'zh', '/zh/' ),
		'ru'      => array( 'ru', '/ru/' ),
	);
}

/** Ma ngon ngu cua trang dang xem; rong neu theo mac dinh cua web. */
function dudubike_seo_lang() {
	if ( ! is_singular() ) { return ''; }
	$slug = (string) get_post_field( 'post_name', get_queried_object_id() );
	foreach ( dudubike_seo_homes() as $lang => $home ) {
		if ( $home[0] === $slug ) { return $lang; }
	}
	$english = array(
		'scooter-rental-price', 'vinfast-scooter-rental', 'hotel-delivery', 'monthly-rental',
		'scooter-rental-my-khe-beach', 'scooter-rental-an-thuong', 'scooter-rental-ngu-hanh-son',
		'how-to-rent-a-scooter-da-nang', 'da-nang-travel-guide',
		'da-nang-3-day-itinerary-electric-motorbike', 'da-nang-to-hoi-an-by-scooter',
		'electric-scooter-licence-vietnam-tourists',
	);
	return in_array( $slug, $english, true ) ? 'en' : '';
}

add_filter( 'language_attributes', function ( $out ) {
	$lang = dudubike_seo_lang();
	return $lang ? preg_replace( '/lang="[^"]*"/', 'lang="' . esc_attr( $lang ) . '"', $out ) : $out;
}, 99 );

add_action( 'wp_head', function () {
	if ( is_singular( 'post' ) ) {
		echo "<style>@media(max-width:600px){.wp-elce{transform:scale(.6);transform-origin:100% 100%}}</style>\n";
	}
	if ( ! is_page() ) { return; }
	$slug  = (string) get_post_field( 'post_name', get_queried_object_id() );
	$homes = dudubike_seo_homes();
	if ( ! in_array( $slug, array_column( $homes, 0 ), true ) ) { return; }
	foreach ( $homes as $lang => $home ) {
		printf( '<link rel="alternate" hreflang="%s" href="%s">' . "\n", esc_attr( $lang ), esc_url( home_url( $home[1] ) ) );
	}
	printf( '<link rel="alternate" hreflang="x-default" href="%s">' . "\n", esc_url( home_url( '/' ) ) );
}, 1 );

add_action( 'template_redirect', function () {
	$map = array(
		'/en'                              => '/',
		'/electric-scooter-rental-da-nang' => '/',
		'/long-term-scooter-rental'        => '/monthly-rental/',
		'/daily-rental'                    => '/scooter-rental-price/#daily',
		'/weekly-rental'                   => '/scooter-rental-price/#weekly',
		'/da-nang-to-hoi-an-by-scooter'    => '/2026/12/31/da-nang-to-hoi-an-by-scooter/',
		'/electric-scooter-guide-vietnam'  => '/2026/12/31/electric-scooter-licence-vietnam-tourists/',
		'/2026/04/23/abc'                  => '/2026/04/23/dich-vu-thue-xe-da-nang/',
	);
	$uri  = isset( $_SERVER['REQUEST_URI'] ) ? wp_unslash( $_SERVER['REQUEST_URI'] ) : '';
	$path = untrailingslashit( (string) wp_parse_url( $uri, PHP_URL_PATH ) );
	if ( isset( $map[ $path ] ) ) {
		wp_safe_redirect( home_url( $map[ $path ] ), 301 );
		exit;
	}
}, 0 );

/** Khoi giao dien (footer...) khong phai trang cho khach: bo khoi sitemap va khong lap chi muc. */
add_filter( 'the_seo_framework_supported_post_types', function ( $types ) {
	return array_values( array_diff( (array) $types, array( 'blocks' ) ) );
} );
add_filter( 'wp_robots', function ( $robots ) {
	if ( is_singular( 'blocks' ) ) { $robots['noindex'] = true; }
	return $robots;
} );
