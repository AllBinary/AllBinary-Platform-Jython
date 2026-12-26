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
# package org.allbinary.logic.util.event.handler

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class BasicEventHandlerInterface(object):
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def addListenerInterface(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.jsinterop.annotations.JsMethod import JsMethod
        raise NotImplementedError()
    

    @java_hints(basicArrayList="BasicArrayList")
    def addListeners(self, basicArrayList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.jsinterop.annotations.JsMethod import JsMethod
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject")
    def fireEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.jsinterop.annotations.JsMethod import JsMethod
        raise NotImplementedError()
    

    def removeAllListeners(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        raise NotImplementedError()
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        from ab.jsinterop.annotations.JsMethod import JsMethod
        raise NotImplementedError()
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from jsinterop.annotations.JsMethod import JsMethod


