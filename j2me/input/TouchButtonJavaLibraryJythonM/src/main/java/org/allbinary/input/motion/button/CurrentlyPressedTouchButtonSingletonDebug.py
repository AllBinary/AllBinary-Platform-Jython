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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.motion.button.CurrentlyPressedTouchButtonSingleton import CurrentlyPressedTouchButtonSingleton


@java_inherited_overloads
class CurrentlyPressedTouchButtonSingletonDebug(CurrentlyPressedTouchButtonSingleton):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("string", None)
        vars(self).setdefault("listString", None)
        vars(self).setdefault("appendText", None)
        vars(self).setdefault("PRESSED_AND_FIRED", None)
        vars(self).setdefault("PRESSED_AND_NOT_FIRED", None)
        vars(self).setdefault("ASSOCIATED_RELEASED_AND_FIRED", None)
        vars(self).setdefault("RELEASED_AND_FIRED", None)
        vars(self).setdefault("RELEASED_AND_FIRED_2", None)
        vars(self).setdefault("RELEASED_AND_NOT_FIRED", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.string = StringUtil.getInstance().EMPTY_STRING
        self.listString = StringUtil.getInstance().EMPTY_STRING
        self.appendText = StringUtil.getInstance().EMPTY_STRING
        self.PRESSED_AND_FIRED = "pressed & fired"
        self.PRESSED_AND_NOT_FIRED = "pressed in button but not fired"
        self.ASSOCIATED_RELEASED_AND_FIRED = "assoc. rel & fired"
        self.RELEASED_AND_FIRED = "rel & fired 1"
        self.RELEASED_AND_FIRED_2 = "rel & fired 2"
        self.RELEASED_AND_NOT_FIRED = "rel & not fired"

    def __init__(self):
        CurrentlyPressedTouchButtonSingletonDebug._java_defaults(self)
        super(CurrentlyPressedTouchButtonSingletonDebug, self).__init__()
        CurrentlyPressedTouchButtonSingletonDebug._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CurrentlyPressedTouchButtonSingletonDebug.instanceC
    

    @java_hints(append="str", touchButtonInput="TouchButtonInput")
    def appendTouchButtonInput(self, append, touchButtonInput):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(unicode(touchButtonInput))
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(append)
        self.appendText = unicode(stringBuffer)
        self.string = unicode(StringMaker().append(self.listString).append(self.appendText))
    

    @java_hints(append="str")
    def append(self, append):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.appendText = unicode(StringMaker().append(self.appendText).append(append))
        self.string = unicode(StringMaker().append(self.listString).append(self.appendText))
    

    @java_hints(x="int", y="int")
    def clearLog(self, x, y):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.appendText = unicode(StringMaker().append(GPoint.toStringStatic(x, y, 0)).append(CommonSeps.getInstance().SPACE))
        self.string = unicode(StringMaker().append(self.listString).append(self.appendText))
    

    def releaseAndNotFired(self):
        self.append(self.RELEASED_AND_NOT_FIRED)
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def releaseAndFired(self, touchButtonInput):
        self.appendTouchButtonInput(self.RELEASED_AND_FIRED, touchButtonInput)
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def releaseAndFired2(self, touchButtonInput):
        self.appendTouchButtonInput(self.RELEASED_AND_FIRED_2, touchButtonInput)
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def releaseAndFiredAssociated(self, touchButtonInput):
        self.appendTouchButtonInput(self.ASSOCIATED_RELEASED_AND_FIRED, touchButtonInput)
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def pressedAndFired(self, touchButtonInput):
        self.appendTouchButtonInput(self.PRESSED_AND_FIRED, touchButtonInput)
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def pressedAndNotFired(self, touchButtonInput):
        self.appendTouchButtonInput(self.PRESSED_AND_NOT_FIRED, touchButtonInput)
    

    @java_hints(index="int")
    def removeAt(self, index):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        touchButtonInput = java_super_call(super(CurrentlyPressedTouchButtonSingletonDebug, self), "removeAt", index)
        self.listString = unicode(self.list_)
        self.string = unicode(StringMaker().append(self.listString).append(self.appendText))
        return touchButtonInput
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def remove(self, touchButtonInput):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        isRemoved = java_super_call(super(CurrentlyPressedTouchButtonSingletonDebug, self), "remove", touchButtonInput)
        self.listString = unicode(self.list_)
        self.string = unicode(StringMaker().append(self.listString).append(self.appendText))
        return isRemoved
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def add(self, touchButtonInput):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        java_super_call(super(CurrentlyPressedTouchButtonSingletonDebug, self), "add", touchButtonInput)
        self.listString = unicode(self.list_)
        self.string = unicode(StringMaker().append(self.listString).append(self.appendText))
    

    def toString(self):
        return self.string

    def __str__(self):
        return self.toString()
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps


def _CurrentlyPressedTouchButtonSingletonDebug_instanceC():
    return CurrentlyPressedTouchButtonSingletonDebug()

lazy_static(CurrentlyPressedTouchButtonSingletonDebug, "instanceC", _CurrentlyPressedTouchButtonSingletonDebug_instanceC)

