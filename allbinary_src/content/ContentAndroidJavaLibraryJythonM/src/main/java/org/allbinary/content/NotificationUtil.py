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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class NotificationUtil(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.android.app.NotificationManager import NotificationManager
        from ab.android.content.Context import Context
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.notificationManager = ResourceUtil.getInstance().getContext().getSystemService(Context.NOTIFICATION_SERVICE)
        if "notificationBuilder" not in vars(self): self.notificationBuilder = None
    

    @staticmethod
    def getInstance():
        return NotificationUtil.SINGLETON
    

    def __init__(self):
        from ab.org.allbinary.content.NotificationBuilder import NotificationBuilder
        from ab.org.allbinary.content.NotificationBuilderAPI23 import NotificationBuilderAPI23
        from ab.org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
        NotificationUtil._init_fields(self)
        SDK_VERSION = AndroidInfoFactory.getInstance().getVersion()
        if SDK_VERSION > 22:
            self.notificationBuilder = NotificationBuilderAPI23()
        else:
            self.notificationBuilder = NotificationBuilder.NULL_NOTIFICATION_BUILDER
    

    @java_hints(command="Command", resource="str", message="str")
    def notify(self, command, resource, message):
        from ab.org.allbinary.content.CommandUriAction import CommandUriAction
        from ab.javax.microedition.lcdui.Command import Command
        from ab.android.app.PendingIntent import PendingIntent
        from ab.android.content.Context import Context
        from ab.android.content.Intent import Intent
        from ab.org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        context = ResourceUtil.getInstance().getContext()
        intent = CommandUriAction.getInstance().getIntent(command)
        integer = ResourceUtil.getInstance().getResourceId(resource)
        FLAG_IMMUTABLE = ((((1) << ((26) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)
        SDK_VERSION = AndroidInfoFactory.getInstance().getVersion()
        pendingIntent = PendingIntent.getActivity(context, 0, intent, (FLAG_IMMUTABLE if SDK_VERSION > 22 else 0))
        if self.notificationBuilder is None:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.EXCEPTION, self, commonStrings.NOT_IMPLEMENTED)
            return
        self.notificationBuilder.build(context, command, message, integer, pendingIntent)
# from javax.microedition.lcdui.Command import Command
# from android.app.Notification import Notification
# from android.app.NotificationManager import NotificationManager
# from android.app.PendingIntent import PendingIntent
# from android.content.Context import Context
# from android.content.Intent import Intent
# from org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _NotificationUtil_SINGLETON():
    return NotificationUtil()

lazy_static(NotificationUtil, "SINGLETON", _NotificationUtil_SINGLETON)

