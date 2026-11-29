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
# package org.allbinary.logic.communication.smtp.event.modules.event.user

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface


class UserEmailEventListenerModule(UserEmailEventListenerInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "userInterface" not in vars(self): self.userInterface = None
    

    def __init__(self, userInterface):
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        UserEmailEventListenerModule._init_fields(self)
        self.userInterface = userInterface
    

    # throws Exception
    def onEmailSendFailure(self, emailEvent):
        from ab.org.allbinary.logic.communication.smtp.BasicEmail import BasicEmail
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        from ab.org.allbinary.logic.communication.smtp.event.EmailEvent import EmailEvent
        from ab.org.allbinary.logic.communication.smtp.queue.EmailQueueFactory import EmailQueueFactory
        to = self.userInterface.getSecondaryEmail()
        email = BasicEmail(emailEvent.getEmailInfo(), to)
        EmailQueueFactory.getInstance().offer(email.getEmail())
    

    # throws Exception
    def onEmailSendRequest(self, emailEvent):
        from ab.org.allbinary.logic.communication.smtp.BasicEmail import BasicEmail
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        from ab.org.allbinary.logic.communication.smtp.event.EmailEvent import EmailEvent
        from ab.org.allbinary.logic.communication.smtp.queue.EmailQueueFactory import EmailQueueFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            self.logUtil.putF("Add Email To Que For Sending: " + unicode(emailEvent), self, "onEmailSendRequest")
        to = self.userInterface.getMainEmail()
        email = BasicEmail(emailEvent.getEmailInfo(), to)
        EmailQueueFactory.getInstance().offer(email.getEmail())
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.smtp.BasicEmail import BasicEmail
# from org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
# from org.allbinary.logic.communication.smtp.event.EmailEvent import EmailEvent
# from org.allbinary.logic.communication.smtp.queue.EmailQueueFactory import EmailQueueFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


