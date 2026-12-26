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
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class EmailsNotUsed(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "emailInfoVector" not in vars(self): self.emailInfoVector = None
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        EmailsNotUsed._init_fields(self)
        self.emailInfoVector = BasicArrayListD()
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.communication.smtp.EmailData import EmailData
        from ab.org.allbinary.data.tree.dom.BasicErrorNodeUtil import BasicErrorNodeUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENT):
                self.logUtil.putF(self.commonStrings.START, self, "toXmlNode")
            node = document.createElement(EmailData.NAME)
            size = self.emailInfoVector.size()
            for index in range(0, size):
                email = self.emailInfoVector.get(index)
                emailNode = email.toXmlNode(document)
                if emailNode is not None:
                    node.appendChild(emailNode)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENT):
                self.logUtil.putF(self.commonStrings.END, self, "toXmlNode()")
            return node
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "toXmlNode()", e)
            error = "Error Processing Order.  Please contact us if error persists.<p/>"
            return BasicErrorNodeUtil.get(document, error)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.BasicErrorNodeUtil import BasicErrorNodeUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


