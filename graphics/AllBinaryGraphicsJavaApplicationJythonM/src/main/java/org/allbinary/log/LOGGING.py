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
# package org.allbinary.log

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LOGGING(object):
    logging = None
    GRAPHICSPAINT = None
    GRAPHICSCREATION = None
    GRAPHICSDELETION = None
    LOADINGERROR = None
    MENUEVENT = None
    MOUSEEVENT = None
    KEYEVENT = None
    ACTIONEVENT = None
    ADJUSTMENTEVENT = None
    COMPONENTEVENT = None
    CONTAINEREVENT = None
    FOCUSEVENT = None
    HIERARCHYEVENT = None
    INPUTEVENT = None
    INVOCATIONEVENT = None
    ITEMEVENT = None
    PAINTEVENT = None
    TEXTEVENT = None
    WINDOWEVENT = None

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
    

    @java_hints(value="str")
    def __init__(self, value):
        LOGGING._init_fields(self)
        self.name = value
        LOGGING.logging.add(value)
    

    @staticmethod
    @java_hints(logType="LOGGING")
    def contains(logType):
        return LOGGING.logging.contains(unicode(logType))
    

    def toString(self):
        return self.name

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil


def _LOGGING_logging():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(LOGGING, "logging", _LOGGING_logging)

def _LOGGING_GRAPHICSPAINT():
    return LOGGING("Graphics Paint")

lazy_static(LOGGING, "GRAPHICSPAINT", _LOGGING_GRAPHICSPAINT)

def _LOGGING_GRAPHICSCREATION():
    return LOGGING("Graphics Creation")

lazy_static(LOGGING, "GRAPHICSCREATION", _LOGGING_GRAPHICSCREATION)

def _LOGGING_GRAPHICSDELETION():
    return LOGGING("Graphics Deletion")

lazy_static(LOGGING, "GRAPHICSDELETION", _LOGGING_GRAPHICSDELETION)

def _LOGGING_LOADINGERROR():
    return LOGGING("Loading Error")

lazy_static(LOGGING, "LOADINGERROR", _LOGGING_LOADINGERROR)

def _LOGGING_MENUEVENT():
    return LOGGING("Menu Action Event")

lazy_static(LOGGING, "MENUEVENT", _LOGGING_MENUEVENT)

def _LOGGING_MOUSEEVENT():
    return LOGGING("Mouse Action Event")

lazy_static(LOGGING, "MOUSEEVENT", _LOGGING_MOUSEEVENT)

def _LOGGING_KEYEVENT():
    return LOGGING("Keyboard Action Event")

lazy_static(LOGGING, "KEYEVENT", _LOGGING_KEYEVENT)

def _LOGGING_ACTIONEVENT():
    return LOGGING("Action Event")

lazy_static(LOGGING, "ACTIONEVENT", _LOGGING_ACTIONEVENT)

def _LOGGING_ADJUSTMENTEVENT():
    return LOGGING("Adjustment Action Event")

lazy_static(LOGGING, "ADJUSTMENTEVENT", _LOGGING_ADJUSTMENTEVENT)

def _LOGGING_COMPONENTEVENT():
    return LOGGING("Component Action Event")

lazy_static(LOGGING, "COMPONENTEVENT", _LOGGING_COMPONENTEVENT)

def _LOGGING_CONTAINEREVENT():
    return LOGGING("Container Action Event")

lazy_static(LOGGING, "CONTAINEREVENT", _LOGGING_CONTAINEREVENT)

def _LOGGING_FOCUSEVENT():
    return LOGGING("Focus Action Event")

lazy_static(LOGGING, "FOCUSEVENT", _LOGGING_FOCUSEVENT)

def _LOGGING_HIERARCHYEVENT():
    return LOGGING("Hierarchy Action Event")

lazy_static(LOGGING, "HIERARCHYEVENT", _LOGGING_HIERARCHYEVENT)

def _LOGGING_INPUTEVENT():
    return LOGGING("Input Action Event")

lazy_static(LOGGING, "INPUTEVENT", _LOGGING_INPUTEVENT)

def _LOGGING_INVOCATIONEVENT():
    return LOGGING("Invocation Action Event")

lazy_static(LOGGING, "INVOCATIONEVENT", _LOGGING_INVOCATIONEVENT)

def _LOGGING_ITEMEVENT():
    return LOGGING("Item Action Event")

lazy_static(LOGGING, "ITEMEVENT", _LOGGING_ITEMEVENT)

def _LOGGING_PAINTEVENT():
    return LOGGING("Paint Action Event")

lazy_static(LOGGING, "PAINTEVENT", _LOGGING_PAINTEVENT)

def _LOGGING_TEXTEVENT():
    return LOGGING("Text Action Event")

lazy_static(LOGGING, "TEXTEVENT", _LOGGING_TEXTEVENT)

def _LOGGING_WINDOWEVENT():
    return LOGGING("Window Action Event")

lazy_static(LOGGING, "WINDOWEVENT", _LOGGING_WINDOWEVENT)

