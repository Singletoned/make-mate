Output docs/demo.gif

Require zsh
Require mate

Set Shell "zsh"
Set FontSize 16
Set Width 820
Set Height 360
Set Padding 20
Set WindowBar Colorful
Set Theme "Catppuccin Mocha"
Set TypingSpeed 55ms

Hide
Type `export PROMPT='$ ' RPROMPT=''`
Enter
Type `demo_dir=$(mktemp -d) && cd "$demo_dir"`
Enter
Type `printf '.PHONY: test greet release\n\ntest: ## run test suite\n\t@echo "All 42 tests passed"\n\n# args: name greeting?=Hello\ngreet: ## greet someone\n\t@printf "%%s, %%s!\\n" "$(GREETING)" "$(NAME)"\n\n# args: version target?=all\nrelease: ## publish a release\n\t@echo "Releasing $(VERSION) ($(TARGET))"\n' > Makefile`
Enter
Type `autoload -Uz compinit && compinit -C && source <(mate --shell-completion zsh)`
Enter
Type "clear"
Enter
Sleep 500ms
Show

Sleep 400ms
Type "mate --list"
Enter
Sleep 1.8s

Type "mate "
Tab
Sleep 1.8s

Type "gr"
Tab
Sleep 600ms
Type "'Ada Lovelace'"
Enter
Sleep 1.6s

Type "mate greet Ada GREETING=Hi"
Enter
Sleep 2.5s
