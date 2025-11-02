// udp_client_menu_shutdown.c

#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <string.h>
#include <arpa/inet.h>

#define PORT 8080
#define MAXLINE 1024

int main() {
    int sockfd;
    char buffer[MAXLINE];
    struct sockaddr_in servaddr;
    socklen_t len;

    // Create UDP socket
    if ((sockfd = socket(AF_INET, SOCK_DGRAM, 0)) < 0) {
        perror("Socket creation failed");
        exit(EXIT_FAILURE);
    }

    // Server address config
    servaddr.sin_family = AF_INET;
    servaddr.sin_port = htons(PORT);
    servaddr.sin_addr.s_addr = INADDR_ANY;

    int choice;

    while (1) {
        printf("\n--- MENU ---\n");
        printf("1. Send word to encrypt\n");
        printf("2. Quit (Shutdown Server)\n");
        printf("Enter choice: ");
        scanf("%d", &choice);
        getchar(); // consume leftover newline

        if (choice == 1) {
            printf("Enter word to encrypt: ");
            fgets(buffer, MAXLINE, stdin);
            buffer[strcspn(buffer, "\n")] = '\0'; // strip newline

            sendto(sockfd, buffer, strlen(buffer), 0,
                   (const struct sockaddr *)&servaddr, sizeof(servaddr));

            int n = recvfrom(sockfd, buffer, MAXLINE, 0,
                             (struct sockaddr *)&servaddr, &len);
            if (n < 0) {
                perror("recvfrom failed");
                break;
            }

            buffer[n] = '\0';
            printf("Encrypted text from server: %s\n", buffer);
        }
        else if (choice == 2) {
            // Send "exit" to shutdown server
            const char *shutdown_msg = "exit";
            sendto(sockfd, shutdown_msg, strlen(shutdown_msg), 0,
                   (const struct sockaddr *)&servaddr, sizeof(servaddr));
            printf("Shutdown command sent to server. Exiting client...\n");
            break;
        }
        else {
            printf("Invalid choice. Please try again.\n");
        }
    }

    close(sockfd);
    return 0;
}



