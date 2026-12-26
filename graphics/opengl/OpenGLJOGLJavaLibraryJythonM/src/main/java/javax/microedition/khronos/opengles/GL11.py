# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package javax.microedition.khronos.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.javax.microedition.khronos.opengles.GL10 import GL10


# Java interface
@java_inherited_overloads
class GL11(GL10):
    GL_ACTIVE_TEXTURE = 34016
    GL_ADD_SIGNED = 34164
    GL_ALPHA_SCALE = 3356
    GL_ALPHA_TEST_FUNC = 3009
    GL_ALPHA_TEST_REF = 3010
    GL_ARRAY_BUFFER = 34962
    GL_ARRAY_BUFFER_BINDING = 34964
    GL_BLEND_DST = 3040
    GL_BLEND_SRC = 3041
    GL_BUFFER_ACCESS = 35003
    GL_BUFFER_SIZE = 34660
    GL_BUFFER_USAGE = 34661
    GL_CLIENT_ACTIVE_TEXTURE = 34017
    GL_CLIP_PLANE0 = 12288
    GL_CLIP_PLANE1 = 12289
    GL_CLIP_PLANE2 = 12290
    GL_CLIP_PLANE3 = 12291
    GL_CLIP_PLANE4 = 12292
    GL_CLIP_PLANE5 = 12293
    GL_COLOR_ARRAY_BUFFER_BINDING = 34968
    GL_COLOR_ARRAY_POINTER = 32912
    GL_COLOR_ARRAY_SIZE = 32897
    GL_COLOR_ARRAY_STRIDE = 32899
    GL_COLOR_ARRAY_TYPE = 32898
    GL_COLOR_CLEAR_VALUE = 3106
    GL_COLOR_WRITEMASK = 3107
    GL_COMBINE = 34160
    GL_COMBINE_ALPHA = 34162
    GL_COMBINE_RGB = 34161
    GL_CONSTANT = 34166
    GL_COORD_REPLACE_OES = 34914
    GL_CULL_FACE_MODE = 2885
    GL_CURRENT_COLOR = 2816
    GL_CURRENT_NORMAL = 2818
    GL_CURRENT_TEXTURE_COORDS = 2819
    GL_DEPTH_CLEAR_VALUE = 2931
    GL_DEPTH_FUNC = 2932
    GL_DEPTH_RANGE = 2928
    GL_DEPTH_WRITEMASK = 2930
    GL_DOT3_RGB = 34478
    GL_DOT3_RGBA = 34479
    GL_DYNAMIC_DRAW = 35048
    GL_ELEMENT_ARRAY_BUFFER = 34963
    GL_ELEMENT_ARRAY_BUFFER_BINDING = 34965
    GL_FRONT_FACE = 2886
    GL_GENERATE_MIPMAP = 33169
    GL_GENERATE_MIPMAP_HINT = 33170
    GL_INTERPOLATE = 34165
    GL_LINE_WIDTH = 2849
    GL_LOGIC_OP_MODE = 3056
    GL_MATRIX_MODE = 2976
    GL_MAX_CLIP_PLANES = 3378
    GL_MODELVIEW_MATRIX = 2982
    GL_MODELVIEW_MATRIX_FLOAT_AS_INT_BITS_OES = 35213
    GL_MODELVIEW_STACK_DEPTH = 2979
    GL_NORMAL_ARRAY_BUFFER_BINDING = 34967
    GL_NORMAL_ARRAY_POINTER = 32911
    GL_NORMAL_ARRAY_STRIDE = 32895
    GL_NORMAL_ARRAY_TYPE = 32894
    GL_OPERAND0_ALPHA = 34200
    GL_OPERAND0_RGB = 34192
    GL_OPERAND1_ALPHA = 34201
    GL_OPERAND1_RGB = 34193
    GL_OPERAND2_ALPHA = 34202
    GL_OPERAND2_RGB = 34194
    GL_POINT_DISTANCE_ATTENUATION = 33065
    GL_POINT_FADE_THRESHOLD_SIZE = 33064
    GL_POINT_SIZE = 2833
    GL_POINT_SIZE_ARRAY_BUFFER_BINDING_OES = 35743
    GL_POINT_SIZE_ARRAY_OES = 35740
    GL_POINT_SIZE_ARRAY_POINTER_OES = 35212
    GL_POINT_SIZE_ARRAY_STRIDE_OES = 35211
    GL_POINT_SIZE_ARRAY_TYPE_OES = 35210
    GL_POINT_SIZE_MAX = 33063
    GL_POINT_SIZE_MIN = 33062
    GL_POINT_SPRITE_OES = 34913
    GL_POLYGON_OFFSET_FACTOR = 32824
    GL_POLYGON_OFFSET_UNITS = 10752
    GL_PREVIOUS = 34168
    GL_PRIMARY_COLOR = 34167
    GL_PROJECTION_MATRIX = 2983
    GL_PROJECTION_MATRIX_FLOAT_AS_INT_BITS_OES = 35214
    GL_PROJECTION_STACK_DEPTH = 2980
    GL_RGB_SCALE = 34163
    GL_SAMPLE_BUFFERS = 32936
    GL_SAMPLE_COVERAGE_INVERT = 32939
    GL_SAMPLE_COVERAGE_VALUE = 32938
    GL_SAMPLES = 32937
    GL_SCISSOR_BOX = 3088
    GL_SHADE_MODEL = 2900
    GL_SRC0_ALPHA = 34184
    GL_SRC0_RGB = 34176
    GL_SRC1_ALPHA = 34185
    GL_SRC1_RGB = 34177
    GL_SRC2_ALPHA = 34186
    GL_SRC2_RGB = 34178
    GL_STATIC_DRAW = 35044
    GL_STENCIL_CLEAR_VALUE = 2961
    GL_STENCIL_FAIL = 2964
    GL_STENCIL_FUNC = 2962
    GL_STENCIL_PASS_DEPTH_FAIL = 2965
    GL_STENCIL_PASS_DEPTH_PASS = 2966
    GL_STENCIL_REF = 2967
    GL_STENCIL_VALUE_MASK = 2963
    GL_STENCIL_WRITEMASK = 2968
    GL_SUBTRACT = 34023
    GL_TEXTURE_BINDING_2D = 32873
    GL_TEXTURE_COORD_ARRAY_BUFFER_BINDING = 34970
    GL_TEXTURE_COORD_ARRAY_POINTER = 32914
    GL_TEXTURE_COORD_ARRAY_SIZE = 32904
    GL_TEXTURE_COORD_ARRAY_STRIDE = 32906
    GL_TEXTURE_COORD_ARRAY_TYPE = 32905
    GL_TEXTURE_MATRIX = 2984
    GL_TEXTURE_MATRIX_FLOAT_AS_INT_BITS_OES = 35215
    GL_TEXTURE_STACK_DEPTH = 2981
    GL_VERTEX_ARRAY_BUFFER_BINDING = 34966
    GL_VERTEX_ARRAY_POINTER = 32910
    GL_VERTEX_ARRAY_SIZE = 32890
    GL_VERTEX_ARRAY_STRIDE = 32892
    GL_VERTEX_ARRAY_TYPE = 32891
    GL_VIEWPORT = 2978
    GL_WRITE_ONLY = 35001
    

    @java_hints(target="int", buffer="int")
    def glBindBuffer(self, target, buffer):
        raise NotImplementedError()
    

    @java_hints(target="int", size="int", data="Buffer", usage="int")
    def glBufferData(self, target, size, data, usage):
        raise NotImplementedError()
    

    @java_hints(target="int", offset="int", size="int", data="Buffer")
    def glBufferSubData(self, target, offset, size, data):
        raise NotImplementedError()
    

    @java_hints(plane="int", equation="list[float]", offset="int")
    def glClipPlanef_j3(self, plane, equation, offset):
        raise NotImplementedError()
    

    @java_hints(plane="int", equation="FloatBuffer")
    def glClipPlanef_j2(self, plane, equation):
        raise NotImplementedError()

    def glClipPlanef(self, *args):
        implementation = GL11.__dict__.get("glClipPlanef_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glClipPlanef(*args)
    

    @java_hints(red="int", green="int", blue="int", alpha="int")
    def glColor4ub(self, red, green, blue, alpha):
        raise NotImplementedError()
    

    @java_hints(size="int", type_="int", stride="int", offset="int")
    def glColorPointer(self, size, type_, stride, offset):
        raise NotImplementedError()
    

    @java_hints(n="int", buffers="list[int]", offset="int")
    def glDeleteBuffers_j3(self, n, buffers, offset):
        raise NotImplementedError()
    

    @java_hints(n="int", buffers="IntBuffer")
    def glDeleteBuffers_j2(self, n, buffers):
        raise NotImplementedError()

    def glDeleteBuffers(self, *args):
        implementation = GL11.__dict__.get("glDeleteBuffers_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glDeleteBuffers(*args)
    

    @java_hints(mode="int", count="int", type_="int", offset="int")
    def glDrawElements(self, mode, count, type_, offset):
        raise NotImplementedError()
    

    @java_hints(n="int", buffers="list[int]", offset="int")
    def glGenBuffers_j3(self, n, buffers, offset):
        raise NotImplementedError()
    

    @java_hints(n="int", buffers="IntBuffer")
    def glGenBuffers_j2(self, n, buffers):
        raise NotImplementedError()

    def glGenBuffers(self, *args):
        implementation = GL11.__dict__.get("glGenBuffers_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glGenBuffers(*args)
    

    @java_hints(target="int", pname="int", params="list[int]", offset="int")
    def glGetBufferParameteriv_j4(self, target, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="IntBuffer")
    def glGetBufferParameteriv_j3(self, target, pname, params):
        raise NotImplementedError()

    def glGetBufferParameteriv(self, *args):
        implementation = GL11.__dict__.get("glGetBufferParameteriv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glGetBufferParameteriv(*args)
    

    @java_hints(pname="int", eqn="list[float]", offset="int")
    def glGetClipPlanef_j3(self, pname, eqn, offset):
        raise NotImplementedError()
    

    @java_hints(pname="int", eqn="FloatBuffer")
    def glGetClipPlanef_j2(self, pname, eqn):
        raise NotImplementedError()

    def glGetClipPlanef(self, *args):
        implementation = GL11.__dict__.get("glGetClipPlanef_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glGetClipPlanef(*args)
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glGetFloatv_j3(self, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(pname="int", params="FloatBuffer")
    def glGetFloatv_j2(self, pname, params):
        raise NotImplementedError()

    def glGetFloatv(self, *args):
        implementation = GL11.__dict__.get("glGetFloatv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glGetFloatv(*args)
    

    @java_hints(light="int", pname="int", params="list[float]", offset="int")
    def glGetLightfv_j4(self, light, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(light="int", pname="int", params="FloatBuffer")
    def glGetLightfv_j3(self, light, pname, params):
        raise NotImplementedError()

    def glGetLightfv(self, *args):
        implementation = GL11.__dict__.get("glGetLightfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glGetLightfv(*args)
    

    @java_hints(face="int", pname="int", params="list[float]", offset="int")
    def glGetMaterialfv_j4(self, face, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(face="int", pname="int", params="FloatBuffer")
    def glGetMaterialfv_j3(self, face, pname, params):
        raise NotImplementedError()

    def glGetMaterialfv(self, *args):
        implementation = GL11.__dict__.get("glGetMaterialfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glGetMaterialfv(*args)
    

    @java_hints(env="int", pname="int", params="list[int]", offset="int")
    def glGetTexEnviv_j4(self, env, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(env="int", pname="int", params="IntBuffer")
    def glGetTexEnviv_j3(self, env, pname, params):
        raise NotImplementedError()

    def glGetTexEnviv(self, *args):
        implementation = GL11.__dict__.get("glGetTexEnviv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glGetTexEnviv(*args)
    

    @java_hints(target="int", pname="int", params="list[float]", offset="int")
    def glGetTexParameterfv_j4(self, target, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="FloatBuffer")
    def glGetTexParameterfv_j3(self, target, pname, params):
        raise NotImplementedError()

    def glGetTexParameterfv(self, *args):
        implementation = GL11.__dict__.get("glGetTexParameterfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glGetTexParameterfv(*args)
    

    @java_hints(target="int", pname="int", params="list[int]", offset="int")
    def glGetTexParameteriv_j4(self, target, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="IntBuffer")
    def glGetTexParameteriv_j3(self, target, pname, params):
        raise NotImplementedError()

    def glGetTexParameteriv(self, *args):
        implementation = GL11.__dict__.get("glGetTexParameteriv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glGetTexParameteriv(*args)
    

    @java_hints(buffer="int")
    def glIsBuffer(self, buffer):
        raise NotImplementedError()
    

    @java_hints(cap="int")
    def glIsEnabled(self, cap):
        raise NotImplementedError()
    

    @java_hints(texture="int")
    def glIsTexture(self, texture):
        raise NotImplementedError()
    

    @java_hints(type_="int", stride="int", offset="int")
    def glNormalPointer(self, type_, stride, offset):
        raise NotImplementedError()
    

    @java_hints(pname="int", param="float")
    def glPointParameterf(self, pname, param):
        raise NotImplementedError()
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glPointParameterfv_j3(self, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(pname="int", params="FloatBuffer")
    def glPointParameterfv_j2(self, pname, params):
        raise NotImplementedError()

    def glPointParameterfv(self, *args):
        implementation = GL11.__dict__.get("glPointParameterfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glPointParameterfv(*args)
    

    @java_hints(size="int", type_="int", stride="int", offset="int")
    def glTexCoordPointer(self, size, type_, stride, offset):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", param="int")
    def glTexEnvi(self, target, pname, param):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="list[int]", offset="int")
    def glTexEnviv_j4(self, target, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="IntBuffer")
    def glTexEnviv_j3(self, target, pname, params):
        raise NotImplementedError()

    def glTexEnviv(self, *args):
        implementation = GL11.__dict__.get("glTexEnviv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glTexEnviv(*args)
    

    @java_hints(target="int", pname="int", params="list[float]", offset="int")
    def glTexParameterfv_j4(self, target, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="FloatBuffer")
    def glTexParameterfv_j3(self, target, pname, params):
        raise NotImplementedError()

    def glTexParameterfv(self, *args):
        implementation = GL11.__dict__.get("glTexParameterfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glTexParameterfv(*args)
    

    @java_hints(target="int", pname="int", param="int")
    def glTexParameteri(self, target, pname, param):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="list[int]", offset="int")
    def glTexParameteriv_j4(self, target, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="IntBuffer")
    def glTexParameteriv_j3(self, target, pname, params):
        raise NotImplementedError()

    def glTexParameteriv(self, *args):
        implementation = GL11.__dict__.get("glTexParameteriv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11)(*args)
        return super(GL11, self).glTexParameteriv(*args)
    

    @java_hints(size="int", type_="int", stride="int", offset="int")
    def glVertexPointer(self, size, type_, stride, offset):
        raise NotImplementedError()
# from java.nio.Buffer import Buffer
# from java.nio.FloatBuffer import FloatBuffer
# from java.nio.IntBuffer import IntBuffer


