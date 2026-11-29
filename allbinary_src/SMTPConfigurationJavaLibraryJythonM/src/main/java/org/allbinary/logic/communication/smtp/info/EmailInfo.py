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
# package org.allbinary.logic.communication.smtp.info

from __future__ import absolute_import, division, print_function, unicode_literals



class EmailInfo(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "basicEmailInfo" not in vars(self): self.basicEmailInfo = None
        if "htmlAttachment" not in vars(self): self.htmlAttachment = None
        if "contentBase" not in vars(self): self.contentBase = None

    def __init__(self, *args):
        if len(args) == 1:
            EmailInfo._constructor1(self, *args)
        elif len(args) == 3:
            EmailInfo._constructor3(self, *args)
    

    def _constructor1(self, basicEmailInfo):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        EmailInfo._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.START, self, commonStrings.CONSTRUCTOR)
        self.init(basicEmailInfo, None, None)
    

    def _constructor3(self, basicEmailInfo, htmlAttachment, contentBase):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        EmailInfo._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.START, self, commonStrings.CONSTRUCTOR)
        self.init(basicEmailInfo, None, None)
    

    def init(self, basicEmailInfo, htmlAttachment, contentBase):
        self.basicEmailInfo = basicEmailInfo
        self.htmlAttachment = htmlAttachment
        self.contentBase = contentBase
    

    def getBasicEmailInfo(self):
        return self.basicEmailInfo
    

    def getHtmlAttachment(self):
        return self.htmlAttachment
    

    def getContentBase(self):
        return self.contentBase
    

    def toString(self):
        return "Email Info: \n " + unicode(self.getBasicEmailInfo())

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


