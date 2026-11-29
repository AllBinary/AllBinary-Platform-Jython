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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class NotificationBuilder(object):
    NULL_NOTIFICATION_BUILDER = None
    

    def build(self, context, command, message, integer, pendingIntent):
        from ab.org.allbinary.android.NullParcelable import NullParcelable
        from ab.javax.microedition.lcdui.Command import Command
        from ab.android.app.PendingIntent import PendingIntent
        from ab.android.content.Context import Context
        from ab.android.os.Parcelable import Parcelable
        return NullParcelable.NULL_PARCELABLE
# from org.allbinary.android.NullParcelable import NullParcelable
# from javax.microedition.lcdui.Command import Command
# from android.app.PendingIntent import PendingIntent
# from android.content.Context import Context
# from android.os.Parcelable import Parcelable


def _NotificationBuilder_NULL_NOTIFICATION_BUILDER():
    return NotificationBuilder()

lazy_static(NotificationBuilder, "NULL_NOTIFICATION_BUILDER", _NotificationBuilder_NULL_NOTIFICATION_BUILDER)

