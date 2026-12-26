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

import time
from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class NotificationUtil(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        self.notificationManager = ResourceUtil.getInstance().getContext().getSystemService(Context.NOTIFICATION_SERVICE)

    def __init__(self):
        NotificationUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return NotificationUtil.SINGLETON
    

    @java_hints(command="Command", resource="str", message="str")
    def notify(self, command, resource, message):
        from ab.org.allbinary.content.CommandUriAction import CommandUriAction
        from ab.javax.microedition.lcdui.Command import Command
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.TsUtil import TsUtil
        context = ResourceUtil.getInstance().getContext()
        intent = CommandUriAction.getInstance().getIntent(command)
        integer = ResourceUtil.getInstance().getResourceId(resource)
        notification = Notification(int(integer), message, int(time.time() * 1000))
        pendingIntent = PendingIntent.getActivity(context, 0, intent, 0)
        notification.setLatestEventInfo(context, command.getLabel(), message, pendingIntent)
        self.notificationManager.notify(TsUtil.getInstance().hashCode(command), notification)
# from javax.microedition.lcdui.Command import Command
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.TsUtil import TsUtil


def _NotificationUtil_SINGLETON():
    return NotificationUtil()

lazy_static(NotificationUtil, "SINGLETON", _NotificationUtil_SINGLETON)

