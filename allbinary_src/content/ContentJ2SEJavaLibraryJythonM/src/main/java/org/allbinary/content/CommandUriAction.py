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
# package org.allbinary.content

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CommandUriAction(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.hashtable = StdUtil.getInstance().createHashtable()

    def __init__(self):
        CommandUriAction._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CommandUriAction.instance
    

    @java_hints(command="Command", url="str")
    def add(self, command, url):
        from ab.javax.microedition.lcdui.Command import Command
        self.hashtable.put(command, url)
    

    @java_hints(command="Command")
    def process(self, command):
        from ab.javax.microedition.lcdui.Command import Command
        try:
            pass
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
    

    @java_hints(command="Command")
    def getIntent(self, command):
        from ab.javax.microedition.lcdui.Command import Command
        url = self.hashtable.get(command)
        return self.intent
# from javax.microedition.lcdui.Command import Command
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable


def _CommandUriAction_instance():
    return CommandUriAction()

lazy_static(CommandUriAction, "instance", _CommandUriAction_instance)

