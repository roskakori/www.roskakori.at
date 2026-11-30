# (German) Unicode survival kit for Python

Published on 2014-10-07

Mentioning Unicode in front of Python developers often provokes negative emotions
or traumatic reactions. Unlike with languages like Java or C#, Python did not support
Unicode from the beginning. As a result, `UnicodeError`s can become a common
occurrence, especially when working with external data.

The aim of the presentation is to enable the developer to design program code in such
a way that internally only Unicode is used. This ensures that special characters like
German umlauts can always be represented correctly and `UnicodeError` can be avoided.

<iframe src="https://www.slideshare.net/slideshow/embed_code/key/4ioVVvpNGTWgyE" width="595" height="485" frameborder="0" marginwidth="0" marginheight="0" scrolling="no" style="border:1px solid #CCC; border-width:1px; margin-bottom:5px; max-width: 100%;" allowfullscreen></iframe>

Unicode ist für viele Python-Entwickler ein Reizthema, da es im Unterschied zu Sprachen wie Java und C# nicht von
Anfang an in die Sprache integriert war. In Folge kann es vor allem beim Arbeiten mit externen Daten schnell zu
einem `UnicodeError` kommen.

Ziel des Vortrag ist, den Entwickler in die Lage zu versetzen, den
Programmcode so zu gestalten, dass intern nur Unicode verwendet wird.
Damit sind Sonderzeichen wie Umlaute korrekt dargestellt und `UnicodeError`
vermieden.

Agenda:

* Wozu Unicode?
* Unicode und Strings in Python
* Die wichtigsten Encodings
* Python Default Encoding
* Terminal Encoding
* Lesen und Schreiben von Unicode
* Umwandlung
* Unterschiede Python 2 und Python 3
