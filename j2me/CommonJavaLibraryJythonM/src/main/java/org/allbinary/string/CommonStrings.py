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
# package org.allbinary.string

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CommonStrings(object):
    instance = None

    def _init_fields(self):
        self.EMPTY = "Empty"
        self.CREATE_IMAGE = "createImage"
        self.PLEASE_WAIT = "Please Wait"
        self.PLEASE_WAIT_FOR_SERVER = "Please Wait Getting Data From Server..."
        self.PERIODS = "..."
        self.LOADING = "Loading..."
        self.CONSTRUCTOR = "Constructor"
        self.START = "Start"
        self.END = "End"
        self.EXCEPTION = "Exception"
        self.EXCEPTION_LABEL = "Exception: "
        self.CLEANUP = "cleanup"
        self.INIT = "init"
        self.CLOSE = "close"
        self.UP = "up"
        self.DOWN = "down"
        self.LEFT = "left"
        self.RIGHT = "right"
        self.DIRECTION_NAME = [self.DOWN, self.LEFT, self.RIGHT, self.UP]
        self.CREATE = "Create"
        self.REMOVE = "Remove"
        self.UPDATE = "Update"
        self.DELETE = "Delete"
        self.delete = "delete"
        self.LOAD = "load"
        self.SAVE = "save"
        self.ADD = "Add"
        self.DROP = "Drop"
        self.INSERT = "Insert"
        self.VISIT = "visit"
        self.START_METHOD_NAME = self.START
        self.END_METHOD_NAME = "end"
        self.GET = "get"
        self.PROCESS = "process"
        self.GET_INSTANCE = "getInstance"
        self.GET_LIST = "getList"
        self.RUN = "run"
        self.START_RUNNABLE = "Start Runnable"
        self.RUNNING = "Running"
        self.END_RUNNABLE = "End Runnable"
        self.DISABLE = "disable"
        self.ENABLE = "enable"
        self.SUCCESS = "Command Success"
        self.FAILURE = "Command Failed"
        self.NOT_IMPLEMENTED = "Not Implemented"
        self.UNKNOWN = "Unknown"
        self.ON_EVENT = "onEvent"
        self.IS_VALID = "isValid"
        self.TOSTRING = "toString"
        self.ADD_LISTENER = "addListener"
        self.REMOVE_LISTENER = "removeListener"
        self.SIZE = "size"

    def __init__(self):
        CommonStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return CommonStrings.instance
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsProperty import JsProperty


def _CommonStrings_instance():
    return CommonStrings()

lazy_static(CommonStrings, "instance", _CommonStrings_instance)

