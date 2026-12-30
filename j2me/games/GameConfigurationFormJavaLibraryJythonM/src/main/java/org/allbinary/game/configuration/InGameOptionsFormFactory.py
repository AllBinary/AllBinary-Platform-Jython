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
# package org.allbinary.game.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InGameOptionsFormFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.SINGLETON = CommandForm.getNullCommandForm()

    def __init__(self):
        InGameOptionsFormFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if InGameOptionsFormFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            InGameOptionsFormFactory.instance = InGameOptionsFormFactory()
        return InGameOptionsFormFactory.instance
    

    @java_hints(commandListener="CommandListener", initInterface="Init", title="str", backgrounBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def init(self, commandListener, initInterface, title, backgrounBasicColor, foregroundBasicColor):
        from ab.org.allbinary.game.configuration.InGameOptionsForm import InGameOptionsForm
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        from ab.org.allbinary.init.Init import Init
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            if self.SINGLETON is CommandForm.getNullCommandForm():
                initInterface.init()
                self.SINGLETON = InGameOptionsForm(commandListener, title, backgrounBasicColor, foregroundBasicColor)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.INIT, e)
    

    def get(self):
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        return self.SINGLETON
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
# from org.allbinary.init.Init import Init
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _InGameOptionsFormFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(InGameOptionsFormFactory, "instance", _InGameOptionsFormFactory_instance)

