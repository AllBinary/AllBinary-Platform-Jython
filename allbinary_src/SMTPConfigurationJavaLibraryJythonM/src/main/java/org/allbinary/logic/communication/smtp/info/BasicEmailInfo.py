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



class BasicEmailInfo(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "subject" not in vars(self): self.subject = None
        if "textBody" not in vars(self): self.textBody = None
        if "emailServerConfigurationInterface" not in vars(self): self.emailServerConfigurationInterface = None
    

    def __init__(self, subject, textBody):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        BasicEmailInfo._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.START, self, commonStrings.CONSTRUCTOR)
        self.subject = subject
        self.textBody = textBody
    

    def getSubject(self):
        return self.subject
    

    def getTextBody(self):
        return self.textBody
    

    def getEmailServerConfigurationInterface(self):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
        return self.emailServerConfigurationInterface
    

    def setEmailServerConfigurationInterface(self, emailServerConfigurationInterface):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
        self.emailServerConfigurationInterface = emailServerConfigurationInterface
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(unicode(self.getEmailServerConfigurationInterface()))
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append("Subject: \n")
        stringBuffer.append(self.getSubject())
        stringBuffer.append("\nText Body: \n")
        stringBuffer.append(self.getTextBody())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    # throws Exception
    def init(self):
        raise RuntimeError()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


