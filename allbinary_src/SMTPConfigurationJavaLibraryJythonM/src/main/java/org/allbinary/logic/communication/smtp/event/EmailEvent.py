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
# package org.allbinary.logic.communication.smtp.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.util.EventObject import EventObject


@java_inherited_overloads
class EmailEvent(EventObject):
    def _java_defaults(self):
        vars(self).setdefault("emailInfo", None)
        vars(self).setdefault("userEmailEventNameData", None)
        vars(self).setdefault("attempts", 0)

    def _init_fields(self):
        if "emailInfo" not in vars(self): self.emailInfo = None
        if "userEmailEventNameData" not in vars(self): self.userEmailEventNameData = None
        if "attempts" not in vars(self): self.attempts = 0
    

    @java_hints(emailEventHandler="object", userEmailEventNameData="UserEmailEventNameData", emailInfo="EmailInfo", attempts="int")
    def __init__(self, emailEventHandler, userEmailEventNameData, emailInfo, attempts):
        EmailEvent._java_defaults(self)
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        super(EmailEvent, self).__init__(emailEventHandler)
        EmailEvent._init_fields(self)
        self.userEmailEventNameData = userEmailEventNameData
        self.emailInfo = emailInfo
    

    def getEmailInfo(self):
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        return self.emailInfo
    

    def getAttempts(self):
        return self.attempts
    

    @java_hints(attempts="int")
    def setAttempts(self, attempts):
        self.attempts = attempts
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("EmailEvent Log: \n")
        stringBuffer.append("Event Name: ")
        stringBuffer.append(unicode(self.userEmailEventNameData))
        stringBuffer.append(unicode(self.getEmailInfo()))
        stringBuffer.append("\nNumber of Attempts: ")
        stringBuffer.appendint(self.getAttempts())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
# from org.allbinary.logic.string.StringMaker import StringMaker


