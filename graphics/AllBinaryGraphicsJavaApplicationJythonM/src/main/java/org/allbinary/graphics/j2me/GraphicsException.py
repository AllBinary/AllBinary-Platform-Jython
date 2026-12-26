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
# package org.allbinary.graphics.j2me

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


@java_inherited_overloads
class GraphicsException(Exception):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("guiLog", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.GuiLog import GuiLog
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.guiLog = GuiLog.getInstance()

    def __init__(self, *args):
        if len(args) == 3:
            GraphicsException.__jconstructor3(self, *args)

    def __jconstructor3(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or isinstance(args[1], basestring)) and (args[2] is None or isinstance(args[2], basestring)):
            GraphicsException._constructor3_2(self, *args)
        else:
            GraphicsException._constructor3_1(self, *args)
    

    @java_hints(msg="str", obj="object", method="str")
    def _constructor3_1(self, msg, obj, method):
        GraphicsException._java_defaults(self)
        super(GraphicsException, self).__init__(msg)
        GraphicsException._init_fields(self)
        try:
            self.guiLog.showDialog(msg)
            self.logUtil.put(msg, obj, method, self)
        except Exception as e:
            pass
    

    @java_hints(msg="str", className="str", method="str")
    def _constructor3_2(self, msg, className, method):
        GraphicsException._java_defaults(self)
        super(GraphicsException, self).__init__(msg)
        GraphicsException._init_fields(self)
        try:
            self.guiLog.showDialog(msg)
            self.logUtil.put(msg, className, method, self)
        except Exception as e:
            pass
# from org.allbinary.logic.communication.log.GuiLog import GuiLog
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


