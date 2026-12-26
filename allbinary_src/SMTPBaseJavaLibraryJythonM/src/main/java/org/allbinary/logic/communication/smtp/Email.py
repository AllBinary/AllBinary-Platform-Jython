# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.logic.communication.smtp

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface


class Email(EmailInterface):
    DEBUG = "mail.debug"
    SMTP_HOST = "mail.smtp.host"
    SMTP_PORT = "mail.smtp.port"
    SMTP_USER = "mail.smtp.user"
    SMTP_RETURN_ADDRESS = "mail.from"
    SMTP_LOCAL_HOST = "mail.smtp.localhost"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "msg" not in vars(self): self.msg = None
        if "properties" not in vars(self): self.properties = None
        if "bs" not in vars(self): self.bs = None
        if "isDebug" not in vars(self): self.isDebug = False

    def __init__(self, *args):
        if len(args) == 7:
            Email._constructor7(self, *args)
        elif len(args) == 8:
            Email._constructor8(self, *args)
    

    @java_hints(from_="str", to="str", subject="str", server="str", textBody="str", htmlAttachment="str", contentBase="str")
    def _constructor7(self, from_, to, subject, server, textBody, htmlAttachment, contentBase):
        Email._init_fields(self)
        self.isDebug = False
        self.init(from_, to, subject, server, textBody, htmlAttachment, contentBase)
    

    @java_hints(from_="str", to="str", subject="str", server="str", textBody="str", htmlAttachment="str", contentBase="str", isDebug="bool")
    def _constructor8(self, from_, to, subject, server, textBody, htmlAttachment, contentBase, isDebug):
        Email._init_fields(self)
        self.isDebug = isDebug
        self.init(from_, to, subject, server, textBody, htmlAttachment, contentBase)
    

    # throws Exception
    @java_hints(from_="str", to="str", subject="str", server="str", textBody="str", htmlAttachment="str", contentBase="str")
    def init_j7(self, from_, to, subject, server, textBody, htmlAttachment, contentBase):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringValidationUtil = StringValidationUtil.getInstance()
            mimeBodyParts = [None] * ((2 if not (stringValidationUtil.isEmpty(htmlAttachment)) else 1))
            mimeBodyParts[0] = MimeBodyPart()
            mimeBodyParts[0].setText(textBody)
            if not (stringValidationUtil.isEmpty(htmlAttachment)):
                internetHeaders = InternetHeaders()
                internetHeaders.addHeader("Content-Type", "text/html")
                if not (stringValidationUtil.isEmpty(contentBase)):
                    internetHeaders.addHeader("Content-Base", contentBase)
                mimeBodyParts[1] = MimeBodyPart(internetHeaders, java_get_bytes(htmlAttachment))
            self.init(server, None, [InternetAddress(from_)], [InternetAddress(to)], None, None, subject, mimeBodyParts)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, "emailConstructor", e)
            raise e
    

    # throws MessagingException
    @java_hints(server="str", authenticator="Authenticator", addresses_from="list[InternetAddress]", addresses_to="list[InternetAddress]", addresses_cc="list[InternetAddress]", addresses_bcc="list[InternetAddress]", subject="str", mimeBodyParts="list[MimeBodyPart]")
    def init_j8(self, server, authenticator, addresses_from, addresses_to, addresses_cc, addresses_bcc, subject, mimeBodyParts):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.PrintStream import PrintStream
        from ab.java.util.Properties import Properties
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        self.properties = Properties()
        self.properties.put(Email.SMTP_HOST, server)
        try:
            hostName = StringUtil.getInstance().EMPTY_STRING
            if StringValidationUtil.getInstance().isEmpty(hostName):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                    self.logUtil.putF("Unable to get HostName so using fake", self, "init()")
                self.properties.put(Email.SMTP_LOCAL_HOST, "FakeHostName")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                self.logUtil.put("Continuing on Exception: Unable to get HostName", self, "init()", e)
            self.properties.put(Email.SMTP_LOCAL_HOST, "FakeHostName")
        if self.isDebug:
            self.properties.put(Email.DEBUG, "true")
        session = Session.getInstance(self.properties, authenticator)
        if self.isDebug:
            session.setDebug(True)
            self.bs = ByteArrayOutputStream()
            printStream = PrintStream(self.bs)
            session.setDebugOut(printStream)
        self.msg = MimeMessage(session)
        self.msg.addFrom(addresses_from)
        self.msg.setRecipients(Message.RecipientType.TO, addresses_to)
        self.msg.setRecipients(Message.RecipientType.CC, addresses_cc)
        self.msg.setRecipients(Message.RecipientType.BCC, addresses_bcc)
        self.msg.setSubject(subject)
        mimeMultipart = MimeMultipart()
        for i in range(0, len(mimeBodyParts)):
            mimeMultipart.addBodyPart(mimeBodyParts[i])
        self.msg.setContent(mimeMultipart)

    def init(self, *args):
        implementation = Email.__dict__.get("init_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Email)(*args)
        return super(Email, self).init(*args)
    

    def getMimeMessage(self):
        return self.msg
    

    def getDebugInfo(self):
        if self.isDebug:
            return "More Logging Before This To Standard Out: " + java_str(java_new_string(unicode(self.bs)))
        else:
            return "Debugging Is Off"
    

    # throws Exception
    def log(self):
        return "\nHashMap: " + (_js if [_js for _js in (unicode(self.toHashMap()),)][0] is not None else "null")
    

    # throws Exception
    def toHashMap(self):
        from ab.org.allbinary.logic.communication.smtp.EmailData import EmailData
        from ab.org.allbinary.logic.communication.smtp.EmailData import EmailData
        from ab.org.allbinary.logic.communication.smtp.EmailData import EmailData
        from ab.org.allbinary.logic.communication.smtp.EmailData import EmailData
        from ab.org.allbinary.logic.communication.smtp.EmailData import EmailData
        from ab.org.allbinary.logic.communication.smtp.EmailData import EmailData
        from ab.org.allbinary.logic.communication.smtp.EmailData import EmailData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            hashMap = StdUtil.getInstance().createHashMap()
            hashMap.put(EmailData.SERVER, self.properties.get(Email.SMTP_HOST))
            addresses = self.msg.getFrom()
            if addresses is not None:
                for index in range(0, len(addresses)):
                    hashMap.put(EmailData.FROM, unicode(addresses[index]))
            addresses = self.msg.getRecipients(Message.RecipientType.TO)
            if addresses is not None:
                for index in range(0, len(addresses)):
                    hashMap.put(EmailData.TO, unicode(addresses[index]))
            addresses = self.msg.getRecipients(Message.RecipientType.CC)
            if addresses is not None:
                for index in range(0, len(addresses)):
                    hashMap.put(EmailData.CC, unicode(addresses[index]))
            addresses = self.msg.getRecipients(Message.RecipientType.BCC)
            if addresses is not None:
                for index in range(0, len(addresses)):
                    hashMap.put(EmailData.BCC, unicode(addresses[index]))
            hashMap.put(EmailData.SUBJECT, self.msg.getSubject())
            mimeMultipart = self.msg.getContent()
            if mimeMultipart is not None:
                index = 0
                while index < mimeMultipart.getCount():
                    content = mimeMultipart.getBodyPart(index).getContent()
                    hashMap.put(EmailData.CONTENT, content)
                    index += 1
            return hashMap
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "toHashMap()", e)
            raise e
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.communication.smtp.EmailData import EmailData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = getattr(ModDomHelper, "createNameValueNodes_j3_2", ModDomHelper.createNameValueNodes)(document, EmailData.NAME, self.toHashMap())
        return node
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.w3c.dom.Document import Document
        raise Exception(CommonStrings.getInstance().NOT_IMPLEMENTED)
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.PrintStream import PrintStream
# from java.util.HashMap import HashMap
# from java.util.Properties import Properties
# from javax.mail.Address import Address
# from javax.mail.Authenticator import Authenticator
# from javax.mail.Message import Message
# from javax.mail.MessagingException import MessagingException
# from javax.mail.Session import Session
# from javax.mail.internet.InternetAddress import InternetAddress
# from javax.mail.internet.InternetHeaders import InternetHeaders
# from javax.mail.internet.MimeBodyPart import MimeBodyPart
# from javax.mail.internet.MimeMessage import MimeMessage
# from javax.mail.internet.MimeMultipart import MimeMultipart
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


