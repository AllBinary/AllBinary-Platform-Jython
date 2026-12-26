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
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.content.NotificationBuilder import NotificationBuilder


@java_inherited_overloads
class NotificationBuilderAPI23(NotificationBuilder):

    def __init__(self):
        super(NotificationBuilderAPI23, self).__init__()
    

    @java_hints(context="Context", command="Command", message="str", integer="int", pendingIntent="PendingIntent")
    def build(self, context, command, message, integer, pendingIntent):
        from ab.javax.microedition.lcdui.Command import Command
        from ab.android.app.Notification import Notification
        from ab.android.app.Notification.Builder import Builder
        from ab.android.app.PendingIntent import PendingIntent
        from ab.android.content.Context import Context
        from ab.android.os.Parcelable import Parcelable
        notification = Builder(context).setSmallIcon(int(integer)).setTicker(message).setWhen(int(time.time() * 1000)).setContentTitle(command.getLabel()).setContentText(message).setContentIntent(pendingIntent).build()
        return notification
# from javax.microedition.lcdui.Command import Command
# from android.app.Notification import Notification
# from android.app.Notification.Builder import Builder
# from android.app.PendingIntent import PendingIntent
# from android.content.Context import Context
# from android.os.Parcelable import Parcelable


