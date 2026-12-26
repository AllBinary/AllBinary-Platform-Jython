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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface


class UserEmailEventListenerModule(UserEmailEventListenerInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "userInterface" not in vars(self): self.userInterface = None
    

    @java_hints(userInterface="UserInterface")
    def __init__(self, userInterface):
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        UserEmailEventListenerModule._init_fields(self)
        self.userInterface = userInterface
    

    # throws Exception
    @java_hints(emailEvent="EmailEvent")
    def onEmailSendFailure(self, emailEvent):
        from ab.org.allbinary.logic.communication.smtp.BasicEmail import BasicEmail
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        from ab.org.allbinary.logic.communication.smtp.event.EmailEvent import EmailEvent
        from ab.org.allbinary.logic.communication.smtp.queue.EmailQueueFactory import EmailQueueFactory
        to = self.userInterface.getSecondaryEmail()
        email = BasicEmail(emailEvent.getEmailInfo(), to)
        EmailQueueFactory.getInstance().offer(email.getEmail())
    

    # throws Exception
    @java_hints(emailEvent="EmailEvent")
    def onEmailSendRequest(self, emailEvent):
        from ab.org.allbinary.logic.communication.smtp.BasicEmail import BasicEmail
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        from ab.org.allbinary.logic.communication.smtp.event.EmailEvent import EmailEvent
        from ab.org.allbinary.logic.communication.smtp.queue.EmailQueueFactory import EmailQueueFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            self.logUtil.putF("Add Email To Que For Sending: " + (_js if [_js for _js in (unicode(emailEvent),)][0] is not None else "null"), self, "onEmailSendRequest")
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


