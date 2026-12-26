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
# package org.allbinary.logic.communication.smtp.event.handler

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class UserEmailEventHandler(object):
    _lock = threading.RLock()

    def _init_fields(self):
        if "emailVector" not in vars(self): self.emailVector = None
        if "emailInfo" not in vars(self): self.emailInfo = None
        if "userEmailEventNameData" not in vars(self): self.userEmailEventNameData = None
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        UserEmailEventHandler._init_fields(self)
        self.emailVector = BasicArrayListD()
    

    # throws Exception
    @java_hints(userEmailEventNameData="UserEmailEventNameData", emailInfo="EmailInfo")
    def receiveEmailInfo(self, userEmailEventNameData, emailInfo):
        with self._lock:
            return UserEmailEventHandler.__dict__["_receiveEmailInfo_unlocked"].__get__(self, UserEmailEventHandler)(userEmailEventNameData, emailInfo)

    @java_hints(userEmailEventNameData="UserEmailEventNameData", emailInfo="EmailInfo")
    def _receiveEmailInfo_unlocked(self, userEmailEventNameData, emailInfo):
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        self.userEmailEventNameData = userEmailEventNameData
        self.emailInfo = emailInfo
        self.fireEmailEvent()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(vector="BasicArrayList")
    def addListener_j1_1(self, vector):
        with self._lock:
            return UserEmailEventHandler.__dict__["_addListener_j1_1_unlocked"].__get__(self, UserEmailEventHandler)(vector)

    @java_hints(vector="BasicArrayList")
    def _addListener_j1_1_unlocked(self, vector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface
        size = vector.size()
        for index in range(0, size):
            userEmailEventListenerInterface = vector.get(index)
            (getattr(self, "addListener_j1_2", self.addListener) if type(self).__name__ == "UserEmailEventHandler" else self.addListener)(userEmailEventListenerInterface)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(emailEventListenerInterface="UserEmailEventListenerInterface")
    def addListener_j1_2(self, emailEventListenerInterface):
        with self._lock:
            return UserEmailEventHandler.__dict__["_addListener_j1_2_unlocked"].__get__(self, UserEmailEventHandler)(emailEventListenerInterface)

    @java_hints(emailEventListenerInterface="UserEmailEventListenerInterface")
    def _addListener_j1_2_unlocked(self, emailEventListenerInterface):
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface
        self.emailVector.add(emailEventListenerInterface)

    def addListener(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "BasicArrayList" for base in type(args[0]).__mro__)):
            return UserEmailEventHandler.__dict__["addListener_j1_1"].__get__(self, UserEmailEventHandler)(*args)
        if len(args) == 1:
            return UserEmailEventHandler.__dict__["addListener_j1_2"].__get__(self, UserEmailEventHandler)(*args)
        implementation = UserEmailEventHandler.__dict__.get("addListener_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, UserEmailEventHandler)(*args)
        return super(UserEmailEventHandler, self).addListener(*args)
    

    @java_hints(emailEventListenerInterface="UserEmailEventListenerInterface")
    def removeListener(self, emailEventListenerInterface):
        with self._lock:
            return UserEmailEventHandler.__dict__["_removeListener_unlocked"].__get__(self, UserEmailEventHandler)(emailEventListenerInterface)

    @java_hints(emailEventListenerInterface="UserEmailEventListenerInterface")
    def _removeListener_unlocked(self, emailEventListenerInterface):
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface
        self.emailVector.remove(emailEventListenerInterface)
    

    # throws Exception
    def fireEmailEvent(self):
        with self._lock:
            return UserEmailEventHandler.__dict__["_fireEmailEvent_unlocked"].__get__(self, UserEmailEventHandler)()

    def _fireEmailEvent_unlocked(self):
        from ab.org.allbinary.logic.communication.smtp.event.EmailEvent import EmailEvent
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface
        emailEvent = EmailEvent(self, self.userEmailEventNameData, self.emailInfo, 0)
        size = self.emailVector.size()
        for index in range(0, size):
            emailEventListenerInterface = self.emailVector.get(index)
            emailEventListenerInterface.onEmailSendRequest(emailEvent)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.smtp.event.EmailEvent import EmailEvent
# from org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface
# from org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
# from org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo


