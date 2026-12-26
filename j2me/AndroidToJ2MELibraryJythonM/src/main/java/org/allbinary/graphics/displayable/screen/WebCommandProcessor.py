# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2022 AllBinary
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
# package org.allbinary.graphics.displayable.screen

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class WebCommandProcessor(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.aboutCommandProcessor = AboutCommandProcessor.getInstance()
        self.WEB_VIEW_ACTIVITY = "org.allbinary.android.activity.WebViewActivity"
        self.list_ = BasicArrayListD()

    def __init__(self):
        WebCommandProcessor._init_fields(self)
    

    @staticmethod
    def getInstance():
        return WebCommandProcessor.instance
    

    @java_hints(midletCommandListener="CommandListener", command="Command", canvas="Canvas")
    def process(self, midletCommandListener, command, canvas):
        from ab.android.content.Context import Context
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.javax.microedition.lcdui.Command import Command
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.android.content.Intent import Intent
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            context = self.aboutCommandProcessor.getContext()
            intent = Intent(context, TsUtil.getInstance().getClassClassLoader(self).loadClass(self.WEB_VIEW_ACTIVITY))
            intent.putExtra(self.aboutCommandProcessor.URL, self.list_.removeAt(0))
            intent.setFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            context.startActivity(intent)
        except ImportError as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "process", e)
# from android.content.Context import Context
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from android.content.Intent import Intent
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.graphics.displayable.screen.AboutCommandProcessor import AboutCommandProcessor


def _WebCommandProcessor_instance():
    return WebCommandProcessor()

lazy_static(WebCommandProcessor, "instance", _WebCommandProcessor_instance)

