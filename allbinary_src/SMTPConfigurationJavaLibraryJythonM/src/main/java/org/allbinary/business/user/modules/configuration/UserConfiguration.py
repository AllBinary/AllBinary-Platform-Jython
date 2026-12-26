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
# package org.allbinary.business.user.modules.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.user.modules.configuration.UserConfigurationInterface import UserConfigurationInterface


class UserConfiguration(UserConfigurationInterface):

    def _init_fields(self):
        if "userEmailConfigurationInterface" not in vars(self): self.userEmailConfigurationInterface = None
        if "timeCreated" not in vars(self): self.timeCreated = None
        if "timeLastModified" not in vars(self): self.timeLastModified = None

    def __init__(self, *args):
        if len(args) == 0:
            UserConfiguration._constructor0(self, *args)
        elif len(args) == 1:
            UserConfiguration._constructor1(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.business.time.created.TimeCreated import TimeCreated
        from ab.org.allbinary.business.time.modified.TimeLastModified import TimeLastModified
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfiguration import UserEmailConfiguration
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationInterface import UserEmailConfigurationInterface
        UserConfiguration._init_fields(self)
        self.userEmailConfigurationInterface = UserEmailConfiguration()
        self.timeCreated = TimeCreated(0)
        self.timeLastModified = TimeLastModified(0)
    

    @java_hints(hashMap="HashMap")
    def _constructor1(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.time.created.TimeCreated import TimeCreated
        from ab.org.allbinary.business.time.modified.TimeLastModified import TimeLastModified
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfiguration import UserEmailConfiguration
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationInterface import UserEmailConfigurationInterface
        UserConfiguration._init_fields(self)
        self.userEmailConfigurationInterface = UserEmailConfiguration(hashMap)
        self.timeCreated = TimeCreated(hashMap.get(EntryData.getInstance().TIMECREATED))
        self.timeLastModified = TimeLastModified(hashMap.get(EntryData.getInstance().LASTMODIFIED))
    

    def getUserEmailConfigurationInterface(self):
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationInterface import UserEmailConfigurationInterface
        return self.userEmailConfigurationInterface
    

    @java_hints(userEmailConfigurationInterface="UserEmailConfigurationInterface")
    def setUserEmailConfigurationInterface(self, userEmailConfigurationInterface):
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationInterface import UserEmailConfigurationInterface
        self.userEmailConfigurationInterface = userEmailConfigurationInterface
    

    def getTimeCreated(self):
        from ab.org.allbinary.business.time.created.TimeCreated import TimeCreated
        return self.timeCreated
    

    def getTimeLastModified(self):
        from ab.org.allbinary.business.time.modified.TimeLastModified import TimeLastModified
        return self.timeLastModified
    

    @java_hints(timeCreated="TimeCreated")
    def setTimeCreated(self, timeCreated):
        from ab.org.allbinary.business.time.created.TimeCreated import TimeCreated
        self.timeCreated = timeCreated
    

    @java_hints(timeLastModified="TimeLastModified")
    def setTimeLastModified(self, timeLastModified):
        from ab.org.allbinary.business.time.modified.TimeLastModified import TimeLastModified
        self.timeLastModified = timeLastModified
# from java.util.HashMap import HashMap
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.time.created.TimeCreated import TimeCreated
# from org.allbinary.business.time.modified.TimeLastModified import TimeLastModified
# from org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfiguration import UserEmailConfiguration
# from org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationInterface import UserEmailConfigurationInterface


