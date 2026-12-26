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
from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface


class BasicEmail(EmailInterface):

    def _init_fields(self):
        if "email" not in vars(self): self.email = None
    

    @java_hints(emailInfo="EmailInfo", to="str")
    def __init__(self, emailInfo, to):
        from ab.org.allbinary.logic.communication.smtp.AbEmail import AbEmail
        from ab.org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        BasicEmail._init_fields(self)
        basicEmailInfo = emailInfo.getBasicEmailInfo()
        self.email = AbEmail(basicEmailInfo.getEmailServerConfigurationInterface().getSmtpServer(), basicEmailInfo.getEmailServerConfigurationInterface().getAccountName(), to, basicEmailInfo.getSubject(), basicEmailInfo.getTextBody(), emailInfo.getHtmlAttachment(), emailInfo.getContentBase())
    

    def getEmail(self):
        return self.email.getEmail()
    

    def getMimeMessage(self):
        return self.email.getMimeMessage()
    

    def getDebugInfo(self):
        return self.email.getDebugInfo()
    

    # throws Exception
    def log(self):
        return self.email.log()
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.email.toHashMap()
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return self.email.toXmlNode(document)
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        return self.email.toXmlDoc()
# from java.util.HashMap import HashMap
# from javax.mail.internet.MimeMessage import MimeMessage
# from org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
# from org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


