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
# package org.allbinary.logic.communication.smtp.configuration.user.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class UserEmailEventsConfigurationInterface(object):
    

    def getEventConfigurationHashMap(self):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
    

    @java_hints(userEmailEventConfigurationInterface="UserEmailEventConfigurationInterface")
    def addUserEmailEventConfiguration(self, userEmailEventConfigurationInterface):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", userEmailEventNameData="UserEmailEventNameData", userInterface="UserInterface")
    def getEventListener(self, abeClientInformation, userEmailEventNameData, userInterface):
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface
# from org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface


