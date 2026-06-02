<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="text" encoding="UTF-8"/>
  <xsl:template match="/">
    <xsl:text>USE moodle;&#10;&#10;</xsl:text>
    <xsl:text>START TRANSACTION;&#10;&#10;</xsl:text>
    <xsl:apply-templates select="users/user"/>
    <xsl:text>&#10;COMMIT;&#10;</xsl:text>
  </xsl:template>
  <xsl:template match="user">
    <xsl:text>INSERT INTO mdl_user (id, auth, confirmed, mnethostid, username, password, firstname, lastname, email, timecreated, timemodified, lastnamephonetic, firstnamephonetic, middlename, alternatename) VALUES (</xsl:text>
    <xsl:value-of select="id"/>
    <xsl:text>, 'manual', 1, 1, '</xsl:text>
    <xsl:value-of select="username"/>
    <xsl:text>', MD5('</xsl:text>
    <xsl:value-of select="password"/>
    <xsl:text>'), '</xsl:text>
    <xsl:value-of select="firstname"/>
    <xsl:text>', '</xsl:text>
    <xsl:value-of select="lastname"/>
    <xsl:text>', '</xsl:text>
    <xsl:value-of select="email"/>
    <xsl:text>', UNIX_TIMESTAMP(), UNIX_TIMESTAMP(), '', '', '', '');&#10;</xsl:text>
  </xsl:template>
</xsl:stylesheet>
