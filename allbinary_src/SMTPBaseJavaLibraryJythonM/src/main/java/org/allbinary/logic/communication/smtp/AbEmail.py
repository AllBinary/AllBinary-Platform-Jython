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


class AbEmail(EmailInterface):

    def _init_fields(self):
        if "email" not in vars(self): self.email = None
    

    @java_hints(server="str", from_="str", to="str", subject="str", textBody="str", htmlAttachment="str", contentBase="str")
    def __init__(self, server, from_, to, subject, textBody, htmlAttachment, contentBase):
        from ab.org.allbinary.logic.communication.smtp.Email import Email
        from ab.org.allbinary.logic.communication.smtp.Email import Email
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        AbEmail._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
            self.email = Email(from_, to, subject, server, textBody, htmlAttachment, contentBase, True)
        else:
            self.email = Email(from_, to, subject, server, textBody, htmlAttachment, contentBase)
    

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
    

    def getEmail(self):
        return self.email
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        return self.email.toXmlDoc()
# from java.util.HashMap import HashMap
# from javax.mail.internet.MimeMessage import MimeMessage
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


