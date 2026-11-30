import json
import os
import urllib.request
import urllib.error

data_dir = "/home/vishxl/clientttss/santeria/data"
images_dir = "/home/vishxl/clientttss/santeria/images"
videos_dir = "/home/vishxl/clientttss/santeria/videos"
os.makedirs(data_dir, exist_ok=True)
os.makedirs(images_dir, exist_ok=True)
os.makedirs(videos_dir, exist_ok=True)

# Full scraped payload
media_and_reviews = {
  "place": {
    "name": "Santería Yemaya y Obatala",
    "address": "C. de Henares, 2, 28981 Parla, Madrid, Spain",
    "phone": "+34 673 57 99 46",
    "rating": 5.0,
    "total_reviews": 25,
    "total_media_items": 46
  },
  "reviews": [
    {
      "index": 1,
      "reviewer_name": "Geraldine carolina Ramirez Atencio",
      "rating": 5,
      "relative_date": "Hace 3 años",
      "review_text": "Muy bonita la tienda! El trato al público espectacular muy familiares, tienen de todo en la tienda, todo en artículos religiosos! Muy recomendado",
      "owner_response_date": "Hace 3 años",
      "owner_response": "Gracias 😊  te esperamos pronto …",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjUi8wAMiYNAUqsXg-6i7jGtliXq2MBJWaHwS8x5vhOXgUT59Ntr=s0"
    },
    {
      "index": 2,
      "reviewer_name": "Guadalupe Muñoz",
      "rating": 5,
      "relative_date": "Hace un año",
      "review_text": "Son gente maravillosa llena de buena vibra te hacen sentir como en casa muy amables y es una tienda muy bonita te antojas de todo sin lugar a dudas lo recomiendo mucho además de quedar feliz con mi pulsera gracias un hermoso regalo 🎁…",
      "owner_response_date": "Hace un año",
      "owner_response": "Hola Guadalupe,\nMuchas gracias por tu reseña y por tus amables palabras. Nos alegra saber que te sentiste a gusto en la tienda y que te encantó tu pulsera.\nUn saludo, Santería Yemayá y Obatalá",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjXURqBylO4QZLMMD6mvUc3aaEt9aUevhU1TgU4zIjNUOHmaUrc6=s0"
    },
    {
      "index": 3,
      "reviewer_name": "Jose Miguel Muñoz Gutierrez",
      "rating": 5,
      "relative_date": "Hace un año",
      "review_text": "Felicidades por vuestro excelente servicio y atención. No solo tienen artículos de gran calidad, además un ambiente de fe y buena energía. Gracias por ser un lugar de luz y guía para nosotros",
      "owner_response_date": "Hace un año",
      "owner_response": "Hola Jose Miguel,\nMuchísimas gracias por tus palabras .Nos llena de alegría saber que has sentido esa buena energía y que valoras tanto nuestros artículos como la atención. Siempre estaremos aquí como un lugar de luz, fe y guía para quienes nos visitan.\n\nUn saludo de parte de Santería Yemayá y Obatalá.",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocI8DXO-4Qh1xwTAsnajl__XINNnEuUFR7nOsya0K8XRSRcvQA=s0"
    },
    {
      "index": 4,
      "reviewer_name": "gamer pro",
      "rating": 5,
      "relative_date": "Hace 9 meses",
      "review_text": "Excelente los abure awo orumila obatala y su apeterbi  de Yemaya los invito a su tienda religiosa con una atención espectacular 👌…",
      "owner_response_date": "Hace 9 meses",
      "owner_response": "Hola,\nmuchas gracias por tu reseña y por destacar nuestra atención. Nos alegra saber que tu experiencia en nuestra tienda ha sido excelente y que te sientes bien recibido.\n\nUn saludo, Santería Yemayá y Obatalá",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjUibAXrBvedb3itMJATGOXfd3vbtmcjhysJLvlx7ja1I44l3bJ5=s0"
    },
    {
      "index": 5,
      "reviewer_name": "Jessica (JJL)",
      "rating": 5,
      "relative_date": "Hace un año",
      "review_text": "Recomendable 100% X 100% he ido a varios sitios y no conseguía que me ayudarán, pero desde que se cruzó en mi camino la madrina y padrino mi vida cambio radicalmente, seriedad, sinceridad, y el gran amor que tiene hacia las personas que necesitan ayuda ya sea espiritualmente, emocionalmente, ellos saben perfectamente el camino exacto para conseguir tus objetivos, y los pasos a seguir para ayudaros en lo que necesitéis,yo estaba perdida en mi vida y cuándo llegué a ellos me salvaron, y me guiaron , me limpiaron , me enseñaron el camino espiritual que tengo que llevar en mi vida  los santos son lo máximo los que ayudan a solventar toda tribulaciones que puedan ir en nuestras vidas , desde que llevo a mí eleggua en mi vida y con la ayuda de los Santos espirituales mi vida está llena de paz interior y espiritual , que más que decir ...que si necesitáis ayuda espiritual  como en esta vida hay de todo , envidias negatividades , no dudéis en sacar una cita con madrina y padrino y os aseguro de verdad que vuestra vida cambiará y conoceréis el trato cercano y cordial que tienen con toda persona que va a buscar ayuda y van a la tienda.. no lo dudéis !!!\nPadrinos !! Ashe!! Ashe!! Ashe!!",
      "owner_response_date": "Hace un año",
      "owner_response": "Hola Jessica,\n\nMuchísimas gracias por compartir tu experiencia con tanto cariño y detalle. Nos llena de alegría saber que has encontrado en nosotros la guía y el apoyo que necesitabas. Para nosotros es un honor poder ayudarte en tu camino espiritual y ver cómo la luz de los Santos transforma vidas como la tuya. ¡Gracias por tu confianza y por tus palabras llenas de energía positiva!\n\nUn saludo con todo nuestro cariño,\nSantería Yemayá y Obatalá",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocKt5lnwogicuIarunmIvdDECVzB_ALVE6Ca7rJF7VKBZSbcgw=s0"
    },
    {
      "index": 6,
      "reviewer_name": "Catherine Aquino soto",
      "rating": 5,
      "relative_date": "Fecha de edición: Hace un año",
      "review_text": "Cuando la vida se nos pone cuesta arriba , solo podemos confiar , en la luz y la verdad , la prosperidad el amor y la paz , para mi son estos magníficos seres humanos que te cogen de la mano y de la oscuridad te llevan a la luz , para mi los mejores , recomendable sin lugar a dudas ….",
      "owner_response_date": "Hace un año",
      "owner_response": "Hola Catherine,\nQué bonitas y emotivas palabras. Te agradecemos profundamente tu confianza y tu cariño. Es un honor para nosotros poder acompañarte y ayudarte en tu camino. Siempre estaremos aquí para ofrecerte luz, apoyo y guía.\n\nUn saludo de parte de todo el equipo de Santería Yemayá y Obatalá.",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocJN6RRV-lQf6YScXESbn33z2HeE1oj13LKQpx28Gn5OVnK5dQ=s0"
    },
    {
      "index": 7,
      "reviewer_name": "Rosa Maria Cruz",
      "rating": 5,
      "relative_date": "Hace un año",
      "review_text": "Recomendable ,trato personal excelente,grandes personas ,gracias por vuestra ayuda, dais luz donde había oscuridad mil gracias 😘…",
      "owner_response_date": "Hace un año",
      "owner_response": "Hola Rosa María,\nmuchas gracias por tus palabras. Nos alegra saber que nuestra ayuda te ha aportado luz y confianza. Tu recomendación significa mucho para nosotros.\n\nUn saludo de todo el equipo de Santería Yemaya y Obatala.",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocJU2-bZFQV9bz39IZQYlt3S7Iohz9CvLAHKCLzVSaxnwTMxew=s0"
    },
    {
      "index": 8,
      "reviewer_name": "Vivian",
      "rating": 5,
      "relative_date": "Hace 3 años",
      "review_text": "Encuentras todo tipo de artículos religiosos y sino te lo buscan.,.sales muy satisfecho, las consultas de tarot como ekuele son magníficas. La tienda muy bonita y acogedora, muy buena ubicación no hay perdida…. sin duda iré siempre q lo necesite… Le doy un 10",
      "owner_response_date": "Hace 3 años",
      "owner_response": "Gracias por tu apreciaciones",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjWT9JXcJXlRNw5IHB2rG_ONdsPZYY-4udcEwT6gjD4hytznNE5wpg=s0"
    },
    {
      "index": 9,
      "reviewer_name": "Patricia Díaz Celada",
      "rating": 5,
      "relative_date": "Hace 3 años",
      "review_text": "Los mejores y más artesanales productos esotéricos. Trato cariñosisimo y personalizado. Apoyo y atención continua. La clientela somos familia para los dueños. Excelente en todos los sentidos y agradecimiento infinito por el apoyo y la dedicación constante y personalizada.",
      "owner_response_date": "Hace 3 años",
      "owner_response": "Gracias 😊 bendiciones …",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjU3weR4V23YWhcEe0E1KcqJxOurz6DEdOT0xUvE6VmagHBh7QBK=s0"
    },
    {
      "index": 10,
      "reviewer_name": "Felix Valdes",
      "rating": 5,
      "relative_date": "Hace 2 años",
      "review_text": "Muy profesionales, excelente 👌 chicas,  muy agradables, ayudan y te explican en todo lo que haga falta, muy buena terminaciones los artículos, variedades de gama, stockaje, productos y artículos de muy buena calidad y terminaciones.…",
      "owner_response_date": "Hace 2 años",
      "owner_response": "Gracias feliz 😊, bendiciones …",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocJ-ohBdbXEZwT75wllbyu96yFD5Q12mY8YBWc4GhqMuK8DLuw=s0"
    },
    {
      "index": 11,
      "reviewer_name": "Ana Modroño",
      "rating": 5,
      "relative_date": "Hace 3 años",
      "review_text": "Si buscas a grandes personas y grandes profesionales este es el lugar correcto.trato amable,cercano, te tratan como de la familia y te orientan de la mejor manera posible para que encuentres tu éxito y bienestar.Los recomiendo encarecidamente,Yosi un amor de persona",
      "owner_response_date": "Hace 3 años",
      "owner_response": "Gracias guapa, saludos y bendiciones 😘…",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocKHl1TB5Tg0i65VPztBQyRiSMyoLieuBEwpuPQrroJmOQvuiA=s0"
    },
    {
      "index": 12,
      "reviewer_name": "david talavera gonzalez",
      "rating": 5,
      "relative_date": "Hace un año",
      "review_text": "Trato muy familiar. Me han hecho una pulsera del elegua y muy contento",
      "owner_response_date": "Hace un año",
      "owner_response": "Gracias, David, por tus palabras y por tu valoración.\n\nEn Santería Yemayá y Obatalá nos alegra saber que quedaste satisfecho con tu pulsera de Eleguá y con el trato recibido.\n\nSiempre es un placer atenderte con cercanía y respeto. ¡Te esperamos pronto!",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjVsEQYVNKgXA5h4U-t0QkpRhKJDFhrFub2BJ7H3tqA0ehGEGgJh=s0"
    },
    {
      "index": 13,
      "reviewer_name": "Vanesa Carranza Sánchez",
      "rating": 5,
      "relative_date": "Hace 9 meses",
      "review_text": "Muy buenos religiosos y muy eficientes y efectivos , estoy muy contenta y satisfecha",
      "owner_response_date": "Hace 9 meses",
      "owner_response": "Hola Vanesa,\nMuchas gracias por tu reseña y por compartir tu satisfacción. Nos alegra saber que el trato y el servicio han sido de tu agrado y que te has sentido bien atendida.\n\nUn saludo cordial, Santería Yemaya y Obatala",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocI9c6ygIVYaRJyvqmvp5eL7QXlm0dVW1v1NjK0Eie-QrPt5hA=s0"
    },
    {
      "index": 14,
      "reviewer_name": "Mariaantonia",
      "rating": 5,
      "relative_date": "Hace 2 años",
      "review_text": "Una tienda preciosa,muy amables y muy buen trato a los clientes,tienen de todo",
      "owner_response_date": "Hace 2 años",
      "owner_response": "¡Hola Mariaantonia!\n\nMuchas gracias por tus amables palabras y por valorar nuestro trabajo. Nos alegra saber que tuviste una experiencia tan positiva en nuestra tienda y que encontraste todo lo que necesitabas. Nos esforzamos cada día por ofrecer la mejor atención y variedad a nuestros clientes.\n\n¡Esperamos verte pronto de nuevo!\n\nUn saludo del equipo de Santería Yemaya y Obatala",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocIH33q9egtjwI7jAw6lM2lwBd9vUJ8O2TxSIm1uLHEZbSDZxg=s0"
    },
    {
      "index": 15,
      "reviewer_name": "Ines Moagui",
      "rating": 5,
      "relative_date": "Hace 3 años",
      "review_text": "Una tienda muy bonita y atendida por sus propietarios con un trato familiar para sus clientes.",
      "owner_response_date": "Hace 2 años",
      "owner_response": "Gracias Inés , si somos una gran familia , y siempre dispuestos a ayudar  ☺️,  bendiciones 😊🙏…",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjUlmRNduqIed3IZFrF7KYCiJZudjU-K4zZBkTqzydq7Wb2gIo6wiA=s0"
    },
    {
      "index": 16,
      "reviewer_name": "Noe Badorrey Diaz",
      "rating": 5,
      "relative_date": "Hace 2 años",
      "review_text": "Los conocí por una feria y cuando subí a la tienda quedé enamorada ,tiene encanto y ellos son maravillosos .",
      "owner_response_date": "Hace 2 años",
      "owner_response": "Gracias noe , encantados de poder ayudarte, bendiciones",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjXKJaftuXbx2ApzkUp73mDcZOeTQ74ZHDmEzbBZfciFW6iVKj-JOg=s0"
    },
    {
      "index": 17,
      "reviewer_name": "johana andrea yepes",
      "rating": 5,
      "relative_date": "Hace 3 años",
      "review_text": "Servicio increíble, trato cercano, si quieres resolver un problema esta es tú tienda.. trabajos bien hechos.",
      "owner_response_date": "Hace 3 años",
      "owner_response": "Gracias por su opinión 😊 bendiciones …",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocJD_4gVNQaGIRg2kT3oGBzU4yaadC1dhqATPq6Hz_wyoqfBTw=s0"
    },
    {
      "index": 18,
      "reviewer_name": "Gloria M.",
      "rating": 5,
      "relative_date": "Hace 3 años",
      "review_text": "Buena accesibilidad al salir de la Renfe de Parla. Un trato increíble con muy buenos precios.",
      "owner_response_date": "Hace 3 años",
      "owner_response": "Gracias por tu visita, te esperamos pronto , bendiciones 🙏…",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocKaJHxquW5JJbkzMM3r2S3vnOiHQWSgYpdTeTLNgX7Fe5GzfaY=s0"
    },
    {
      "index": 19,
      "reviewer_name": "Alexandra Sacrieriu",
      "rating": 5,
      "relative_date": "Hace un año",
      "review_text": "Yosay gracias por la atención siempre.",
      "owner_response_date": "Hace un año",
      "owner_response": "Hola Alexandra,\nmuchas gracias por tu reseña y por tus palabras. Nos alegra saber que valoras nuestra atención.\nUn saludo, Santería Yemayá y Obatalá",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjX29Nx87QWYxdd9FrV_16Qi1_qBTXYtIstsKG60L27maxqOCTa4=s0"
    },
    {
      "index": 20,
      "reviewer_name": "Isabel Cris Narvaez",
      "rating": 5,
      "relative_date": "Hace 3 años",
      "review_text": "La mejor atención, encontré todo lo que necesitaba y logré resolver mi problema, volveré !",
      "owner_response_date": "Hace 3 años",
      "owner_response": "Me alegra saber que resolviste tu problema, te esperamos pronto , bendiciones",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocJis6p4uq_7DXrPNjUzuaqZU9cPGddbsytU47-yNJUQvWK7-g=s0"
    },
    {
      "index": 21,
      "reviewer_name": "H C M",
      "rating": 5,
      "relative_date": "Hace 7 meses",
      "review_text": "Muy amables",
      "owner_response_date": "Hace 7 meses",
      "owner_response": "Hola,\n\nMuchas gracias por tu reseña y por destacar el trato de Santería Yemaya y Obatala. Nos alegra saber que tu experiencia fue positiva.\n\nUn saludo, Equipo de Santería Yemaya y Obatala",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjWCdH1O2ce8hoX9ywAeOOaCajxGajLH60GUbXBqyoSyDJHN0od6Cg=s0"
    },
    {
      "index": 22,
      "reviewer_name": "Marilú Carrion",
      "rating": 5,
      "relative_date": "Hace un año",
      "review_text": "Son encantadores 10 de 10",
      "owner_response_date": "Hace un año",
      "owner_response": "Hola Marilú,\n\nMuchísimas gracias por tu reseña y por esas palabras tan bonitas. Nos alegra saber que te has sentido bien atendida.\n¡Aquí estaremos siempre que lo necesites!\n\nUn saludo del equipo de Santería Yemayá y Obatalá",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocLgxJ3rg0X-z9cg9K5V1kB-sXuy3XzZil7JVmBB8IH1u1Zt7g=s0"
    },
    {
      "index": 23,
      "reviewer_name": "Diana Carolina",
      "rating": 5,
      "relative_date": "Hace un año",
      "review_text": "Super recomendados…..",
      "owner_response_date": "Hace un año",
      "owner_response": "Hola, Diana Carolina\n\n¡Muchísimas gracias por tu valoración y por recomendarnos! Nos alegra saber que tu experiencia en Santería Yemayá y Obatalá fue positiva.\n\nUn saludo con cariño de todo el equipo",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjVHWRXxZ0sF9W9HnbKZX7sZtfBtYL4Ed6WvEAPRNIIBCqNEP4kG=s0"
    },
    {
      "index": 24,
      "reviewer_name": "Jk Obono",
      "rating": 5,
      "relative_date": "Hace un año",
      "review_text": "Los mejores",
      "owner_response_date": "Hace un año",
      "owner_response": "Hola Kimberly,\n\n¡Muchas gracias por tu valoración de 5 estrellas! Nos alegra saber que tu experiencia fue positiva.\n\nUn saludo,\nSantería Yemayá y Obatalá",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a-/ALV-UjWyDYcW7AXbyQip6JJcrfJ2wPVYCy3WQJaGP1rQN1SbNldlPoU=s0"
    },
    {
      "index": 25,
      "reviewer_name": "caterine aquino soto",
      "rating": 5,
      "relative_date": "Hace 10 meses",
      "review_text": "Servicio excepcional",
      "owner_response_date": "Hace 10 meses",
      "owner_response": "Hola Caterine,\n\nGracias por tu valoración. Nos alegra saber que tu experiencia fue positiva y que confíes en nosotros. Aquí estaremos siempre que lo necesites.\n\nUn saludo, Equipo de Santería Yemayá y Obatalá",
      "reviewer_photo_url": "https://lh3.googleusercontent.com/a/ACg8ocIFKlnMH5BpugImIaQq9TK_1DULR-UbOKSSdVE0jq_-IWHRsA=s0"
    }
  ],
  "photos": [
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9T4k_x2gu4ipiv_xnUbN_b2oavH5I592-Z6CB9N7NpvMqhDLBKk-oaUcDU9YjroQRX9m68AGBG7t0rDVY6K89uVpXUjT6LXG52AtwUu005zXt1qCS_NIdbvWeNKKRLjH9mZN5zL=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9RsFOKnVSTKf6JIs4xT_C0DSbjc9MUaexSLTmC9N8DGpoAxEO2v43BC6JfAMUjPmHc0AUTT_NdfmVsEr-4wAngjsT7TSg7TD6ijnhkhi058W8hQEpZYtG87sZUwu_v7lhyJHH8=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9Q85qKYXjV_xKk_KMePdV0uEEMQUxQgEYwWQ6J-jB67gtKbCclcqkBekZv2s55V8ahvpV5hULy5M3zKd8UogcVLE4CCLGKgDcl-h3sAjlm0lQQ1jg3JD-Dq-2exVPUb26bktcmZ=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9RjSxr3fhii9wsIEBVGQ3Vr7tra5-Vt0d2P-MEHcxuwyRNeCTHsIU8tD_7LA2AqDcnvG5qAZpALeUeCC2dZtvnhWQvUK9USAEFgREOfis9Bx6kk0wZK9jcLwROlT8QnuQKCKx8s=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9R8mRI_Ox1R9qbqoL_xDR-Wm5d3SscC7tm1w26KlioK-l2D5UR-O4JThPbAAnKrewKX8nTzonv6cZDppIWi1N0MWqjQudiHzU0tEiqCiICEGHpoZVHzu2OmhEL2-8XRa5M7YVU=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9R_lLnrwljfT50HMnAx559Q7YzASdpTHOJ39F3_jHRZQVOV7NPdAJMcig9ZSK4w_BM5rwe2K-tfsvT_2GpIHw1FB2v7ruXwbJZMyd28dAYIEl-7FJKA1hWfvXlNbDaL2a_4ET_ZnA=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9Q2oL7Flr-6L2WI2q1leEDs8ldca358sh8whw5RT68KB4I97qGI37Xbznk53mlUZ3URKz756p9RMR_hzRAB_mf6cdR0L8-cN8UN54XCTCHmu6wbMofjrG2nZuVE6ngeDNj-Bs3jhQ=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TdIRDzAcnQ7R7E05EE01Pf0pVF1PY_XiTuVLE-v6vzPdHf7HDoZTscBXteJFxm75B-nAi03X8al8hHLokilSqAsQ5Rq5eLY3VBosiMuNF1mfSjOVIhO8kRcp43HKFoSnPqXkwJ=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9Q8aDsLp0YdcinICaODndXFO093QueEckdPkgVt2yIFJ0-hq90arQ776klmac3uj7wk-wWVdAar2MuJVRnbF_kbkIGrUHIeDTwzvMPfdOe51a2yTu_mRb6p_nnM-lQsP5ipzWvI=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9QV32YE49CfyHAOTfzdgk0UItzASbbrfei-CVddtWJJwGRfBskdYaWDSCLNdVon6BrVUWqqlVPuzunToEd-Z2hI5iesjUC-pQn5wzHxDwlX7eYNmVZVzr3rFnWChn2NeAU25q55=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TCB3aoqp5x_p3It2BmCbdsZCNarkszbl09oSw1yQbAtG9kzOfQiBs-Sa4yDOAFLDEBJ4Luf36w7_BuHmsdY4LXUsWTk8tWaKWR9N-AcHn0NIUrNlLW6Sv4f9DJjQUZhqs09VWz1A=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TuBFbmi_JG5XnL6p-huM23Ikp582PfBnEClVEAPue6rICO8s4uHnIHUhPW-dh3hqISpmNpn1p24JCeOOk-y2swiEUHyAY469bhJtXHvfHvxcotthCSg6eVOPJhVgvMP5E_biWFLw=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9SvVExbQL6u_V7PwheXZ5LRjnhfOH_gQSQYUozgoGGXB9nR2yqJA6Tq5EWQIrvnKUvHmajGUZpj8OL14Fp6IfETZqqOGrZsGl7PeuXkgfoSOXpxeiK62xYPTIwULc2wfrH2DkNa=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9QqVWkI9Df_3tSqrzwiprgc49tIQtclIGlmH6c5VKkATN2JxoQgc60J8wmRr-Z0Lr7frJCsHqigR3E98kSjxvHUIzAtHIIMj9hIdWOOHK-OFX5KYNosqcvxIzrOnp3ANm3_fgyULuUVp6XC=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9SgMgYmM34PBVhzgJ2PPLCkmqQaB0IPbUiVIywoh6vPCgOhjUH5ismFqNAcDWDxe829Z2PXcXv8_zeO3vrvt7jhkkoRrGSnqJCiKR7pOT55upPZqD3IVco13HK_JFEWzP4h9JROmQ=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9T60-6uvtmMBoK4nKb9WbvHCPKcbfyAneVsbbNUpV_irbxfqpMRCpLA6Dx8_o4-cpj4bxb4WX-wuQZpecsEU2MRH3FiiY8kvtoyIds-vFjDJUgCWAyF1xAehPBNpFKvEsB5jIJ-eg=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9RHNp5XVKdamJEC1qXWyZSJ7YYsFM19DEZzIaXlBxWx0BJ0uOwLZFk1t9hT-0LcKvb1kpOE4uTzBSpO51MMYw5C1iGfoMUpPCrwLjfx7nR-M1cqTGKORZB6g2mszOLlc7UdWLpH=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TteRcVyJK8_eRDW1SqrUriAPp5I6Ksm8TTvgkhsQ_UHPYWm7wEsGfHMxRAHKOWR_vF4PtYlkU4KZZK1_4jjNrvppbQDHEPRuQMMAE0M49gsjqlhESn9aLIcpkNHlvxLk1er98=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TC-ydgJuZID52sG1ZuxMMpJGkyUdwSy824ZwNRbYRUqo2mx2nHemg6sUTzUkCdvspiQ65tc15_0FNZJynOMQpHYW5-EAEmhyzRynwLKmf2PvDJij7WW5i7a44vp_uDAxMNbVbbmQ=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9Q_zCk8eYE039_OvUjRpwsQjjBCSAZ_tTh5bKl1TllcPqOdKFV8m4AQYd7QfzwyBdHLMPWjUb0cxKY8i6b41BgdABNKkK9XNniu6Y1K4Dk8Qt5ImfMkNjIOs7Wx163J0-jXJzCkyA=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TMi9valTTsL43OWFYd8eqv4GaR9VhwFIKADiJ7839Pzlm5IxbA4Q6lnyW8pDjuFpIoB2Za8-NijyUSOhmiKi9hbqXgK3aduglAYOGD4_MLVREljUhGrGxBhNqctGlWmRKba9AJ=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9Tq0sC27VDCbBN3JfykR3d-vPrc0jznVljO1iMHMeLmcsGkmyWXidt9G4hC1SgoWFvS6TQYCOzULx4_zzc4WUUlDFOa1dd0JeAzeLR0oE6MWJR7HkGBY3pVmzGf-aIP624gQoo=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9THJdIAc5ASL6hMRzNy-IuBO9Nan7hTSx9q_jnpojFrAz5apDXtF7buCxPUih9pd4il7vgNDiysjLtBYS7aDT5iWS7KLqMRwZ--XtnCdMbn1ZWcQgn89R0HxA3iwVx3gO2U-KrMVA=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9S3kBSAKCxoIouQpwQemgH6do743o4vW4hYFCg_sZvEHNJVtjB9go20KvHeeSwaRqyE8jsK71seZwbx1tR23rclfsVLl64FbeFaewBSbl9VOz955HFvPF5gDp5rI_Xdq6-eAOWg7w=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TBUnotZ-6IO1KhPXIaO47c6kPZyLlji0Nm_3bVGugw1Q-WC7M9qJ7KytURG2tNfx51Nc83g57Kk1ySo9TVV1tB0MR-JGsKrZyjiiTXu1ED_G2hXQ_fVAl0P74i5hL7MWLveonPLA=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9SB4B6dud55HkbCTLV5XL9oIDLrykm44u2gxmlqSWfljV8F7EcV7p24QDbL2-LMLDyvM2EBCqo3IBfYFzAJvY5Z9WQycYZqHidN15EBajw5z2oLqXH2zU9Fm3LT6WiJu55XAcSAwg=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9QkjEHmhm0QhcKhHrSDIxOjg7lRq1oN9tS2rLohQA-7xlE93NasoNVo0t9RcsIdE06BrlTisSMNkmo8494s4xTwuDpz6CSAl0UaEgBKg9hoj9PqTNGMmqoQLUkQmZXvMZTZ4dbC=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9RRua6adcO8roQBeWf0zE9bY-oP7c-YzvIKFXbcVhW3UTNBZduXQTH4dwZZnWgfkbw0JLEQsxkZBSqam03Ytg-3kDazNmMLWC-KcCYfvBSxXTt5X7ArBu3YMLmtTID1zDPmXe4=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9RpAQpGeQbrAWvDVsZWodk_55LOzl9ud9TdBVW0WxT74-_I_18puMC1tKSDLtA8yrmoHK1vE2YUbaNdngWiKeXSicNWz1cGYTu_3kKF-9hqh8_SRLYXgCEyV6eY3cmQyCSfVKTF6A=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9RGnRhgA25RzoMmZpmrklYH8gPtSsuaJ8E2sw1QzNRNMn_yQCOz4YT8ycNZCunahIakxdR0e9n8Uvl5kJE3BN4A1ewU4CTO4GKMLksjdo7Qif-2soTgw8O3b8y-CjfqT0431CPVvQ=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TvwObXrBmETxIgcgRmY0Cal0DAZnKORE7dKiI3h5XR9mRnH3pHUi6FhZ8bcAwyScdH7pbD_RrLhlJEutDtFfYXN09ViOlEclszRYn9Gky3lWJYUtSvZ5Jl-zhg9ktsHikjkeZg=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9Sn-1v66oVtQDyzglNTHv1NVzDUe2gCNj82uNavkx3AZzLeCAHE9ZG5otxMibHrsu6CjhAx6sMSg6Xk7ovokbcUPXp7W8-admsbWwMOvLrPeNj1XxAKOP0LIdBlM3lEWCD4RGWvug=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TBdl4_8A89j8q6_3ACTJSbpLD6hz3CNpwskyJipkVBu5wwuQXZn_s3dI1qwfj9RaK3nki_YP7tEesaULjXuQUoH1LWGNT6jLKLxZSSEQqgZ6AYFQYj9auJumIe5WhDdH8Odbng=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9SFfpVJx828_HxGe4BeRVg8yl72oeYIrlDWcbfTSnosFeJkWLspC_za_iFwIS3JZ5If_-YOrR8otcE0inps427p6mEZLEvPwFe8wHZSz8lvInRGGx2Y9oSyqcKSMIAehJyjhkNtyw=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TzS3BhwuZzct9xShI-nHNuo4z0suJW1512S7tC3XHc8Rj5Dd6GywiVQtshTg24Q1j-ofakmRg23ESIy2e7XNOifdnL2kCWSeZ_ERNnjjxbWWWGcTKo_a7UOZ30MF_Ttpb59tLkCw=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9SHhFMq3hSGHMx-lxXne9u9bdCTr0u0Ks3h7IkNa615DO4fJMpJPS7qfHmI-Lrz8fc45WQ5TGWbRSzwc_y7Tm52kc6RbuIhC1f-sSx36c4PlN0C_ZELu2j7CDBjcIlFY47kxgCL=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9S5YJAfF9S3prdbe60aVofJnEEJbWNQkC3cZavBvLLfHjTikTrmoP8rXoXYepvlaHpf9Cproocm_Ef3ITv-Iq7iHjFQ6tC51feXK0EBbl9mytZ2jbO1ehwNA6XFCBBHaNd1cdkEYg=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9T4aig_LwRI5NR8deORm46rR3iVnF-Fb3owOMXdXW-3ynDxd4PUE8PSjLy1_KNZGDKNg6BjxXUMb_ZFV9zbB2M5EjCg907HLqzJh6QfnXOX-bn1a36jDAyQX-cRU1JZwN0ZyIrf=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9TtWSkoxV9uM6ZSVB_-3BdVnFOVdJU6Fach-0miohu9SkGiGkIB37TERA7TjcQotrTZckH8P6l0061VRS5wiTg7rrUhZlq9w8B2t2SXalE0ll-j_2eeiLFtSiiQLbBCRpBc4XyP=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9ScoLUU4_JeJHrgln3OZgmgo5YkzvysmePXAcqMfhRBJc7y2WDWtql5YX0GhQoK1BWYXCbZePc1z6yxFo9onZ2pBa-tQ-EYT-IwHOe-IYv9Yg74U2hmcIzEvsJ621gYKRaER280YA=s0",
    "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9Q7MeSS0rUJ2JjD5xvHpQK_L3YYEHqbB7BhY6F3Be-5XtqrXuo7qMaUT21l0X4KTwuuUJbsKcUcTRRKDYwwey7WYLn_YusKsk4mCrxRGZyY0BUn_2dDfMEjay3PYjtL_udB-gQ=s0"
  ],
  "videos": [
    {
      "id": "video_1",
      "video_url": "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9QUK2hCZ2JqC7IJVbszCnr_E2Qj-nwAsudPUL-oDydv9kUTqfm_dMBDse_wrqDKcs9I1LFsDRGMqqjVJyjXeWaAhbGP4UQi0cdVRDXNsJXaMCPBvrbffFJh2onbwMRFo-dkxEwrKQ=m18",
      "duration": "0:14"
    },
    {
      "id": "video_2",
      "video_url": "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9QFMbC_83m9FFxyXLw45ZqGVJNWWlSV1tfo0dbPOy2ovjIwkdkPPUe757zjMfWQurN1UW2sfAAZSSaNQPSxq-EWUc5s-yenu9oJGYVqLnyO93Hg8eda8W0LI7J2Rr8v3OatCRuw-Q=m18",
      "duration": "0:38"
    },
    {
      "id": "video_3",
      "video_url": "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9SB0gOHvb2A0kL_Xd0H3YEZ6RY4IgAIgMDoKiUByjD79tiowr88VgGTEZJ7ort3-bD4IPPiO4BWy4YLrI2xfdYyVO5FvZiU4TyweMNRRW5ZUQgKb2AEaJCJzfoW8DnXAxVicMH-=m18",
      "duration": "0:30"
    },
    {
      "id": "video_4",
      "video_url": "https://lh3.googleusercontent.com/gps-cs-s/ANWiy9Qff-nV6E38tKCtjqBoS8cb0OUhL4Ns0wnN2P7YGrhsGy0-iE_5yycCaWKfkS68Ap_h8Lhye90Rrd-4FuZOTYPHT8b1zh3gx6x-gTj3zWGQlR3hlZnJAJcff1ehQI_-kVRqE3mu=m18",
      "duration": "0:14"
    }
  ]
}

# Save reviews JSON
with open(os.path.join(data_dir, "reviews_spanish.json"), "w", encoding="utf-8") as f:
    json.dump(media_and_reviews["reviews"], f, ensure_ascii=False, indent=2)

# Save complete media and reviews JSON
with open(os.path.join(data_dir, "santeria_complete_dataset.json"), "w", encoding="utf-8") as f:
    json.dump(media_and_reviews, f, ensure_ascii=False, indent=2)

print("Saved JSON datasets successfully.")
